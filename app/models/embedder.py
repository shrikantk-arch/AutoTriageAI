from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib
import os
from ..config import MODELS_DIR


class TFIDFEmbedder:
    def __init__(self):
        self.vectorizer = None
        self.path = os.path.join(MODELS_DIR, 'tfidf_vectorizer.joblib')

    def fit(self, texts: List[str]):
        self.vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2), min_df=2)
        self.vectorizer.fit(texts)
        joblib.dump(self.vectorizer, self.path)
        return self

    def load(self):
        if os.path.exists(self.path):
            self.vectorizer = joblib.load(self.path)
        else:
            raise FileNotFoundError("Vectorizer not found. Train via scripts/train_classifier.py")
        return self

    def transform(self, texts: List[str]):
        if self.vectorizer is None:
            self.load()
        return self.vectorizer.transform(texts)
