from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix
from .calibrate import predictions


def evaluate(model, texts, labels, threshold):
    pred = predictions(model, texts, threshold)
    classes = sorted(set(labels) | set(pred))
    return {
        "accuracy": accuracy_score(labels, pred),
        "macro_f1": f1_score(labels, pred, average="macro", zero_division=0),
        "report": classification_report(labels, pred, output_dict=True, zero_division=0),
        "labels": classes,
        "confusion_matrix": confusion_matrix(labels, pred, labels=classes).tolist(),
    }
