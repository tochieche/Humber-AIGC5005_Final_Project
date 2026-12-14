import json
from .config import DATA, INTENTS


def load(path=DATA):
    raw = json.loads(path.read_text(encoding="utf8"))
    expected = {"train", "val", "test", "oos_train", "oos_val", "oos_test"}
    if set(raw) != expected:
        raise ValueError("Dataset splits do not match the published schema")
    if any(
        not isinstance(row, list) or len(row) != 2 or not all(isinstance(v, str) and v for v in row)
        for rows in raw.values()
        for row in rows
    ):
        raise ValueError("Invalid labelled utterance")
    return raw


def select(raw, split):
    return [(text, label) for text, label in raw[split] if label in INTENTS] + [
        (text, "oos") for text, _ in raw["oos_" + split]
    ]
