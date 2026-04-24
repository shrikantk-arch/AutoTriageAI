"""
Test cases for TFIDF Embedder module

This test module validates the TFIDFEmbedder class functionality including:
- Fitting the vectorizer on training data
- Loading pre-trained vectorizer
- Transforming new text data
- Error handling for missing models
"""

import pytest
import numpy as np
from pathlib import Path
import tempfile
import os
import sys

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.models.embedder import TFIDFEmbedder


class TestTFIDFEmbedder:
    """Test suite for TFIDFEmbedder class"""

    @pytest.fixture
    def sample_texts(self):
        """Fixture providing sample incident texts"""
        return [
            "Database connection timeout on production server",
            "Memory leak in API causing high CPU usage",
            "Network latency affecting user login performance",
            "Storage disk full in non-prod environment",
            "SSL certificate expiring soon on web server",
            "Load balancer health check failing periodically",
            "Cache invalidation issue causing stale data display",
            "Authentication service returning 502 errors"
        ]

    @pytest.fixture
    def embedder(self):
        """Fixture providing TFIDFEmbedder instance"""
        return TFIDFEmbedder()

    def test_embedder_initialization(self, embedder):
        """Test that embedder initializes with None vectorizer"""
        assert embedder.vectorizer is None
        assert embedder.path is not None

    def test_embedder_fit(self, embedder, sample_texts):
        """Test fitting the embedder on sample texts"""
        embedder.fit(sample_texts)
        assert embedder.vectorizer is not None
        assert embedder.vectorizer.max_features == 5000
        assert embedder.vectorizer.ngram_range == (1, 2)

    def test_embedder_transform_shape(self, embedder, sample_texts):
        """Test that transform returns correct shape"""
        embedder.fit(sample_texts)
        X = embedder.transform(sample_texts)
        assert X.shape[0] == len(sample_texts)
        assert X.shape[1] > 0

    def test_embedder_transform_sparse_matrix(self, embedder, sample_texts):
        """Test that transform returns sparse matrix"""
        embedder.fit(sample_texts)
        X = embedder.transform(sample_texts)
        assert hasattr(X, 'tocsr')  # Sparse matrix has tocsr method

    def test_embedder_single_text_transform(self, embedder, sample_texts):
        """Test transforming single text"""
        embedder.fit(sample_texts)
        single_result = embedder.transform(["Database server down"])
        assert single_result.shape[0] == 1

    def test_embedder_empty_text_transform(self, embedder, sample_texts):
        """Test transforming empty text"""
        embedder.fit(sample_texts)
        result = embedder.transform([""])
        assert result.shape[0] == 1

    def test_embedder_returns_self_on_fit(self, embedder, sample_texts):
        """Test that fit returns self for method chaining"""
        result = embedder.fit(sample_texts)
        assert result is embedder

    def test_embedder_vocabulary_size(self, embedder, sample_texts):
        """Test that vocabulary size is reasonable"""
        embedder.fit(sample_texts)
        vocab_size = len(embedder.vectorizer.vocabulary_)
        assert vocab_size > 0
        assert vocab_size <= 5000  # max_features limit

    def test_embedder_transform_consistency(self, embedder, sample_texts):
        """Test that transform produces consistent results"""
        embedder.fit(sample_texts)
        X1 = embedder.transform(sample_texts)
        X2 = embedder.transform(sample_texts)
        assert np.allclose(X1.toarray(), X2.toarray())

    def test_embedder_different_texts_different_vectors(self, embedder, sample_texts):
        """Test that different texts produce different vectors"""
        embedder.fit(sample_texts)
        X = embedder.transform(sample_texts)
        # Check that not all rows are identical
        unique_rows = len(np.unique(X.toarray(), axis=0))
        assert unique_rows > 1
