"""Train candidates, select on validation only, record runs, register chosen model."""

import csv
import hashlib
import importlib.metadata
import json
import platform
import statistics
import time
from datetime import datetime, timezone
from uuid import uuid4
import joblib
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import f1_score, accuracy_score
from .config import DATA, REGISTRY, REPORTS, SETTINGS, METRICS
from .dataset import load, select
from .audit import audit
from .pipeline import build
from .calibrate import predictions
from .evaluate import evaluate
from .fetch_data import ensure_data
from .framework import TorchClassifier


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def training_fingerprint(rows):
    return hash_bytes(json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode())


def log(record):
    REPORTS.mkdir(exist_ok=True)
    with (REPORTS / "runs.jsonl").open("a", encoding="utf8") as out:
        out.write(json.dumps(record) + "\n")


def make_candidate(name, seed):
    if name == "majority":
        return make_pipeline(TfidfVectorizer(), DummyClassifier(strategy="most_frequent"))
    if name == "naive_bayes":
        return make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), MultinomialNB(alpha=0.3))
    if name == "logistic":
        return build()
    if name == "pytorch_mlp":
        return TorchClassifier(seed)
    raise ValueError(name)


def train():
    ensure_data()
    raw = load()
    tr = select(raw, "train")
    va = select(raw, "val")
    xt, yt = zip(*tr)
    xv, yv = zip(*va)
    fingerprint = training_fingerprint(tr)
    session = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:8]
    results = []
    candidates = {}
    for name in ["majority", "naive_bayes", "logistic", "pytorch_mlp"]:
        for seed in SETTINGS["seeds"]:
            started = time.perf_counter()
            model = make_candidate(name, seed).fit(xt, yt)
            if name == "majority":
                threshold = 0.0
            else:
                threshold = max(
                    SETTINGS["thresholds"],
                    key=lambda t: (
                        f1_score(yv, predictions(model, xv, t), average="macro", zero_division=0),
                        t,
                    ),
                )
            pred = predictions(model, xv, threshold)
            score = f1_score(yv, pred, average="macro", zero_division=0)
            record = {
                "session": session,
                "approach": name,
                "seed": seed,
                "threshold": threshold,
                "validation_macro_f1": float(score),
                "validation_accuracy": float(accuracy_score(yv, pred)),
                "seconds": time.perf_counter() - started,
                "training_sha256": fingerprint,
                "raw_sha256": hash_bytes(DATA.read_bytes()),
                "settings": SETTINGS,
            }
            results.append(record)
            log(record)
            candidates[name, seed] = (model, threshold)
    means = {}
    for name in ["majority", "naive_bayes", "logistic", "pytorch_mlp"]:
        scores = [r["validation_macro_f1"] for r in results if r["approach"] == name]
        means[name] = {
            "mean": statistics.mean(scores),
            "std": statistics.pstdev(scores),
            "min": min(scores),
            "max": max(scores),
        }
    # Predeclared rule: best mean, prefer simplest within 0.01.
    best = max(x["mean"] for x in means.values())
    winner = next(n for n in means if means[n]["mean"] >= best - SETTINGS["tie_tolerance"])
    model, threshold = candidates[winner, SETTINGS["seed"]]
    xs, ys = zip(*select(raw, "test"))
    started = time.perf_counter()
    model.predict_proba([xs[0]])
    latency = time.perf_counter() - started
    test = evaluate(model, xs, ys, threshold)
    p = predictions(model, xs, threshold)
    probabilities = model.predict_proba(xs)
    errors = sorted(
        [
            (float(row.max()), i)
            for i, (row, a, b) in enumerate(zip(probabilities, ys, p))
            if a != b
        ],
        reverse=True,
    )
    # Save only labels/confidence and row IDs: no raw customer-like utterances in analysis.
    worst = [
        {"test_row": i, "true": ys[i], "predicted": p[i], "confidence": confidence}
        for confidence, i in errors[:20]
    ]
    REPORTS.mkdir(exist_ok=True)
    REGISTRY.mkdir(exist_ok=True)
    final = {
        "session": session,
        "winner": winner,
        "seed": SETTINGS["seed"],
        "threshold": threshold,
        "validation": means,
        "test": test,
        "audit": audit(raw),
        "training_sha256": fingerprint,
        "raw_sha256": hash_bytes(DATA.read_bytes()),
        "latency_seconds": latency,
        "worst_errors": worst,
    }
    (REPORTS / "final.json").write_text(json.dumps(final, indent=2))
    with (REPORTS / "results.csv").open("w", newline="") as out:
        w = csv.DictWriter(
            out,
            fieldnames=[
                "approach",
                "seed",
                "threshold",
                "validation_macro_f1",
                "validation_accuracy",
                "seconds",
            ],
        )
        w.writeheader()
        for r in results:
            w.writerow({k: r[k] for k in w.fieldnames})
    with (REPORTS / "worst_errors.csv").open("w", newline="") as out:
        w = csv.DictWriter(out, fieldnames=["test_row", "true", "predicted", "confidence"])
        w.writeheader()
        w.writerows(worst)
    version = REGISTRY / session
    version.mkdir()
    model_file = version / "model.joblib"
    joblib.dump({"model": model, "threshold": threshold}, model_file, compress=3)
    libraries = {
        p: importlib.metadata.version(p)
        for p in ("scikit-learn", "torch", "joblib", "numpy", "scipy")
    }
    metadata = {
        "version": session,
        "python": platform.python_version(),
        "libraries": libraries,
        "settings": SETTINGS,
        "metrics": final,
        "model_sha256": hash_bytes(model_file.read_bytes()),
    }
    (version / "metadata.json").write_text(json.dumps(metadata, indent=2))
    (version / "MODEL_CARD.md").write_text(f"""# Model card — {session}
## Intended use
Local English-language restaurant intent routing with explicit customer confirmation and staff handoff.
## Model
{winner}, seed {SETTINGS["seed"]}, confidence threshold {threshold}.
## Data
CLINC150 public crowdsourced stand-in, 1300 train / 340 validation / 1360 test; 12 intents and OOS.
Training SHA-256: {fingerprint}.
## Results
Test macro F1 {test["macro_f1"]:.4f}; accuracy {test["accuracy"]:.4f}; latency {latency:.6f} s.
## Limits
Test is OOS-heavy; earlier checkpoint looked at the published test benchmark before final comparison, so final score is not an untouched external estimate. No real deployment data, no multilingual/slot extraction, no autonomous sends.
""")
    (REGISTRY / "current.txt").write_text(session + "\n")
    log(
        {
            "session": session,
            "event": "selected_final",
            "winner": winner,
            "training_sha256": fingerprint,
            "test_macro_f1": test["macro_f1"],
            "model_sha256": metadata["model_sha256"],
        }
    )
    # Compatibility metrics for existing member tests.
    METRICS.write_text(
        json.dumps({"held_out": test, "audit": final["audit"], "threshold": threshold}, indent=2)
    )
    print(
        json.dumps(
            {
                "winner": winner,
                "validation": means,
                "test_macro_f1": test["macro_f1"],
                "test_accuracy": test["accuracy"],
                "latency": latency,
                "version": session,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    train()
