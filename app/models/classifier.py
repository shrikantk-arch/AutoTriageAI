from typing import List, Tuple
import numpy as np
import joblib
import os
from sklearn.linear_model import LogisticRegression
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from ..config import MODELS_DIR

LABELS = ["P1","P2","P3","P4"]

class SeverityClassifier:
    def __init__(self):
        self.model = None
        self.path = os.path.join(MODELS_DIR, 'sev_clf_calibrated.joblib')

    def fit(self, X, y):
        base = LogisticRegression(max_iter=200, class_weight='balanced')
        self.model = CalibratedClassifierCV(base, cv=3, method='isotonic')
        self.model.fit(X, y)
        joblib.dump(self.model, self.path)
        return self

    def load(self):
        if os.path.exists(self.path):
            self.model = joblib.load(self.path)
        else:
            raise FileNotFoundError("Classifier not found. Run scripts/train_classifier.py")
        return self

    def predict_proba(self, X) -> np.ndarray:
        if self.model is None:
            self.load()
        return self.model.predict_proba(X)

    def top(self, probs) -> Tuple[str, float]:
        idx = int(np.argmax(probs))
        return LABELS[idx], float(probs[idx])
