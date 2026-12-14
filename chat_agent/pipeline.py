from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from .config import SEED


def build():
    return Pipeline(
        [
            (
                "features",
                FeatureUnion(
                    [
                        ("words", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
                        (
                            "chars",
                            TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2),
                        ),
                    ]
                ),
            ),
            ("classifier", LogisticRegression(C=8, max_iter=1000, random_state=SEED)),
        ]
    )
