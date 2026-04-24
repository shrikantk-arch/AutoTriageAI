"""
Test cases for Severity Classifier module

This test module validates the SeverityClassifier class functionality including:
- Model initialization
- Fitting on training data
- Making predictions
- Probability predictions
- Label extraction
- Error handling
"""

import pytest
import numpy as np
from pathlib import Path
import sys
import tempfile
import os

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.models.classifier import SeverityClassifier, LABELS


class TestSeverityClassifier:
    """Test suite for SeverityClassifier class"""

    @pytest.fixture
    def sample_training_data(self):
        """Fixture providing sample training data"""
        # Create synthetic sparse matrix-like data
        X = np.random.rand(20, 100)
        y = ['P1', 'P2', 'P3', 'P4'] * 5
        return X, y

    @pytest.fixture
    def classifier(self):
        """Fixture providing SeverityClassifier instance"""
        return SeverityClassifier()

    def test_classifier_initialization(self, classifier):
        """Test that classifier initializes with None model"""
        assert classifier.model is None
        assert classifier.path is not None

    def test_labels_constant(self):
        """Test that LABELS constant is correct"""
        assert LABELS == ["P1", "P2", "P3", "P4"]
        assert len(LABELS) == 4

    def test_classifier_fit(self, classifier, sample_training_data):
        """Test fitting the classifier"""
        X, y = sample_training_data
        classifier.fit(X, y)
        assert classifier.model is not None

    def test_classifier_fit_returns_self(self, classifier, sample_training_data):
        """Test that fit returns self for method chaining"""
        X, y = sample_training_data
        result = classifier.fit(X, y)
        assert result is classifier

    def test_classifier_predict_proba_shape(self, classifier, sample_training_data):
        """Test that predict_proba returns correct shape"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = classifier.predict_proba(X[:5])
        assert probs.shape[0] == 5
        assert probs.shape[1] == 4  # 4 severity levels

    def test_classifier_predict_proba_sums_to_one(self, classifier, sample_training_data):
        """Test that probabilities sum to 1"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = classifier.predict_proba(X[:5])
        sums = np.sum(probs, axis=1)
        np.testing.assert_array_almost_equal(sums, np.ones(5))

    def test_classifier_top_label_extraction(self, classifier, sample_training_data):
        """Test extracting top label from probabilities"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = np.array([0.1, 0.2, 0.6, 0.1])
        label, confidence = classifier.top(probs)
        assert label == "P3"
        assert confidence == 0.6

    def test_classifier_top_returns_tuple(self, classifier, sample_training_data):
        """Test that top method returns tuple of label and confidence"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = np.array([0.25, 0.25, 0.25, 0.25])
        result = classifier.top(probs)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_classifier_top_confidence_is_float(self, classifier, sample_training_data):
        """Test that confidence returned is float"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = np.array([0.1, 0.2, 0.6, 0.1])
        label, confidence = classifier.top(probs)
        assert isinstance(confidence, float)

    def test_classifier_single_prediction(self, classifier, sample_training_data):
        """Test prediction on single sample"""
        X, y = sample_training_data
        classifier.fit(X, y)
        single_sample = X[0:1]
        probs = classifier.predict_proba(single_sample)
        assert probs.shape[0] == 1

    def test_classifier_batch_prediction(self, classifier, sample_training_data):
        """Test batch prediction on multiple samples"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = classifier.predict_proba(X)
        assert probs.shape[0] == X.shape[0]

    def test_classifier_probability_range(self, classifier, sample_training_data):
        """Test that probabilities are between 0 and 1"""
        X, y = sample_training_data
        classifier.fit(X, y)
        probs = classifier.predict_proba(X)
        assert np.all(probs >= 0) and np.all(probs <= 1)
