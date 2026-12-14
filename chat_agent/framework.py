"""Small CPU-only PyTorch classifier on training-only TF-IDF features."""

import numpy as np
import torch
from torch import nn
from sklearn.feature_extraction.text import TfidfVectorizer
from .config import SETTINGS


class TorchClassifier:
    def __init__(self, seed):
        self.seed = seed

    def fit(self, texts, labels):
        torch.set_num_threads(SETTINGS["torch_threads"])
        torch.manual_seed(self.seed)
        self.classes_ = np.unique(labels)
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2), sublinear_tf=True, max_features=SETTINGS["torch_features"]
        )
        x = torch.tensor(self.vectorizer.fit_transform(texts).toarray(), dtype=torch.float32)
        y = torch.tensor(np.searchsorted(self.classes_, labels), dtype=torch.long)
        self.net = nn.Sequential(
            nn.Linear(x.shape[1], SETTINGS["torch_hidden"]),
            nn.ReLU(),
            nn.Dropout(0.15),
            nn.Linear(SETTINGS["torch_hidden"], len(self.classes_)),
        )
        optimizer = torch.optim.Adam(self.net.parameters(), lr=SETTINGS["torch_lr"])
        loss = nn.CrossEntropyLoss()
        self.net.train()
        for _ in range(SETTINGS["torch_epochs"]):
            for idx in torch.randperm(len(y)).split(SETTINGS["torch_batch"]):
                optimizer.zero_grad()
                error = loss(self.net(x[idx]), y[idx])
                error.backward()
                optimizer.step()
        self.net.eval()
        return self

    def predict_proba(self, texts):
        x = torch.tensor(self.vectorizer.transform(texts).toarray(), dtype=torch.float32)
        with torch.no_grad():
            return torch.softmax(self.net(x), dim=1).numpy()
