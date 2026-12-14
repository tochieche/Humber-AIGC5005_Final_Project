from sklearn.metrics import f1_score


def predictions(model, texts, threshold):
    probabilities = model.predict_proba(texts)
    return [
        str(model.classes_[row.argmax()]) if row.max() >= threshold else "oos"
        for row in probabilities
    ]


def choose(model, texts, labels):
    options = [round(i / 100, 2) for i in range(30, 81, 5)]
    scores = {
        t: f1_score(labels, predictions(model, texts, t), average="macro", zero_division=0)
        for t in options
    }
    threshold = max(options, key=lambda t: (scores[t], t))
    return threshold, scores
