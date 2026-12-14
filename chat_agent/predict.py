from functools import lru_cache
import joblib
from .config import MODEL
from .input import clean


@lru_cache(maxsize=1)
def artifact():
    if not MODEL.is_file():
        raise ValueError("Train first: python -m chat_agent.train")
    return joblib.load(MODEL)


def predict(text):
    bundle = artifact()
    row = bundle["model"].predict_proba([clean(text)])[0]
    score = float(row.max())
    label = str(bundle["model"].classes_[row.argmax()]) if score >= bundle["threshold"] else "oos"
    return label, score
