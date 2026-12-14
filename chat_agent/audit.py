from collections import Counter
from .dataset import load, select


def audit(raw=None):
    raw = load() if raw is None else raw
    rows = {s: select(raw, s) for s in ("train", "val", "test")}

    # norm = lambda text: " ".join(text.casefold().split())
    def norm(text):
        return " ".join(text.casefold().split())

    unique = {s: {norm(t) for t, _ in r} for s, r in rows.items()}
    return {
        "split_counts": {s: len(r) for s, r in rows.items()},
        "classes": {s: dict(Counter(label for _, label in r)) for s, r in rows.items()},
        "exact_normalized_overlap": {
            f"{a}:{b}": len(unique[a] & unique[b])
            for a, b in [("train", "val"), ("train", "test"), ("val", "test")]
        },
    }
