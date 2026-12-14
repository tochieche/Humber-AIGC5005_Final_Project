import json
import joblib
from .config import MODEL, METRICS
from .dataset import load, select
from .audit import audit
from .pipeline import build
from .calibrate import choose
from .evaluate import evaluate


def train():
    raw = load()
    parts = {s: select(raw, s) for s in ("train", "val", "test")}
    (xt, yt), (xv, yv), (xs, ys) = [tuple(zip(*parts[s])) for s in ("train", "val", "test")]
    model = build().fit(xt, yt)
    threshold, scores = choose(model, xv, yv)
    MODEL.parent.mkdir(exist_ok=True)
    joblib.dump({"model": model, "threshold": threshold}, MODEL, compress=3)
    result = {
        "audit": audit(raw),
        "threshold": threshold,
        "validation_macro_f1": scores,
        "held_out": evaluate(model, xs, ys, threshold),
    }
    METRICS.write_text(json.dumps(result, indent=2))
    print(
        "Test accuracy:",
        result["held_out"]["accuracy"],
        "Macro F1:",
        result["held_out"]["macro_f1"],
    )
    return result


if __name__ == "__main__":
    train()
