# Unit Test Documentation

## Overview
This document provides comprehensive documentation for the unit test suite of the Incident AI POC application.

## Test Coverage

### 1. Embedder Module Tests (`test_embedder.py`)
Tests for the TFIDFEmbedder class which converts incident text into numerical embeddings.

#### Test Cases:
- **test_embedder_initialization**: Verifies embedder initializes with None vectorizer
- **test_embedder_fit**: Tests fitting the vectorizer on training data
- **test_embedder_transform_shape**: Validates output shape matches input
- **test_embedder_transform_sparse_matrix**: Confirms sparse matrix format
- **test_embedder_single_text_transform**: Tests single text transformation
- **test_embedder_empty_text_transform**: Tests handling of empty text
- **test_embedder_returns_self_on_fit**: Validates method chaining support
- **test_embedder_vocabulary_size**: Checks vocabulary stays within limits
- **test_embedder_transform_consistency**: Ensures reproducible results
- **test_embedder_different_texts_different_vectors**: Validates different texts produce different embeddings

**Coverage**: 10 test cases

---

### 2. Classifier Module Tests (`test_classifier.py`)
Tests for the SeverityClassifier class which predicts incident severity levels.

#### Test Cases:
- **test_classifier_initialization**: Verifies classifier initializes with None model
- **test_labels_constant**: Validates severity labels constant
- **test_classifier_fit**: Tests model fitting on training data
- **test_classifier_fit_returns_self**: Validates method chaining
- **test_classifier_predict_proba_shape**: Checks probability matrix shape (samples × 4 labels)
- **test_classifier_predict_proba_sums_to_one**: Validates probabilities are normalized
- **test_classifier_top_label_extraction**: Tests extracting highest probability label
- **test_classifier_top_returns_tuple**: Validates tuple return format
- **test_classifier_top_confidence_is_float**: Confirms confidence is float type
- **test_classifier_single_prediction**: Tests prediction on single sample
- **test_classifier_batch_prediction**: Tests batch predictions
- **test_classifier_probability_range**: Validates probabilities in [0,1] range

**Coverage**: 12 test cases
**Severity Levels Tested**: P1, P2, P3, P4

---

### 3. Policy Module Tests (`test_policy.py`)
Tests for the Policy class which applies business rules to classify incidents.

#### Test Cases:
- **test_policy_initialization**: Verifies policy initializes with default keywords
- **test_p1_keyword_detection**: Tests P1 keyword detection (production outage, data loss, security breach)
- **test_p1_keyword_case_insensitive**: Validates case-insensitive matching
- **test_p1_keyword_not_found**: Tests negative case for P1 keywords
- **test_p2_keyword_detection**: Tests P2 keyword detection (degraded, latency, slow)
- **test_p2_keyword_case_insensitive**: Validates case-insensitive matching
- **test_nonprod_marker_detection**: Tests non-production environment detection (UAT, SIT, dev)
- **test_nonprod_marker_dev**: Specific test for dev environment
- **test_nonprod_marker_staging**: Specific test for staging environment
- **test_nonprod_marker_not_found**: Tests production environment correctly identified
- **test_policy_apply_returns_dict**: Validates return type
- **test_policy_apply_has_all_flags**: Ensures all expected flags present
- **test_policy_multiple_keywords**: Tests multiple keywords in single text
- **test_security_breach_keyword**: Tests security breach detection
- **test_custom_policy_instance**: Tests creating policy with custom keywords

**Coverage**: 15 test cases
**Policy Flags Tested**: p1_keyword_hit, p2_keyword_hit, nonprod_marker

---

### 4. Assignment Service Tests (`test_assignment.py`)
Tests for the Assignment service which ranks engineers for incident resolution.

#### Test Cases:
- **test_jaccard_identical_sets**: Tests Jaccard similarity with identical sets (expected: 1.0)
- **test_jaccard_no_overlap**: Tests Jaccard with no overlap (expected: 0.0)
- **test_jaccard_partial_overlap**: Tests partial overlap case
- **test_jaccard_empty_sets**: Tests empty set handling
- **test_jaccard_one_empty_set**: Tests mixed empty/non-empty sets
- **test_score_engineer_basic**: Tests basic engineer scoring
- **test_score_engineer_high_skill_match**: Validates skill matching impact
- **test_score_engineer_oncall_advantage**: Tests on-call status affects score
- **test_score_engineer_workload_penalty**: Tests workload penalizes score
- **test_score_engineer_p1_urgency_boost**: Tests P1 incidents boost score
- **test_rank_engineers_returns_list**: Tests return type
- **test_rank_engineers_respects_top_n**: Tests top_n parameter
- **test_rank_engineers_includes_score**: Tests score field present
- **test_rank_engineers_sorted_by_score**: Tests descending sort by score

**Coverage**: 14 test cases
**Scoring Factors Tested**: Skills, Domain, On-call Status, Workload, Severity

---

### 5. Utils Module Tests (`test_utils.py`)
Tests for utility functions like decision logging.

#### Test Cases:
- **test_log_decision_creates_file**: Tests log file creation
- **test_log_decision_adds_timestamp**: Validates timestamp addition
- **test_log_decision_preserves_data**: Tests data integrity
- **test_log_decision_appends_to_file**: Tests append-mode operation
- **test_log_decision_valid_json**: Tests output is valid JSON

**Coverage**: 5 test cases

---

## Running Tests

### Install Test Dependencies
```bash
pip install pytest pytest-cov
```

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test Module
```bash
pytest tests/test_classifier.py -v
```

### Run with Coverage Report
```bash
pytest tests/ --cov=app --cov-report=html
```

### Run Specific Test
```bash
pytest tests/test_classifier.py::TestSeverityClassifier::test_classifier_fit -v
```

---

## Test Statistics

| Module | Test Cases | Categories |
|--------|-----------|-----------|
| Embedder | 10 | Initialization, Fitting, Transformation, Validation |
| Classifier | 12 | Initialization, Fitting, Predictions, Validation |
| Policy | 15 | Keywords, Case-sensitivity, Environment Detection |
| Assignment | 14 | Similarity, Scoring, Ranking, Sorting |
| Utils | 5 | File Operations, Data Integrity, Format |
| **Total** | **56** | - |

---

## Coverage Goals

- **Statement Coverage**: ≥ 80%
- **Branch Coverage**: ≥ 75%
- **Line Coverage**: ≥ 85%

---

## Test Execution Flow

```
1. Initialize test environment (conftest.py)
2. Load fixtures and sample data
3. Execute test functions
4. Validate assertions
5. Clean up resources
6. Generate coverage report
```

---

## Test Data

### Sample Incidents
- Production outages
- Performance degradation
- Security breaches
- Non-production issues
- Various severity levels (P1-P4)

### Sample Engineers
- Different skill sets
- Various domains
- Different workload states
- On-call and off-call statuses

---

## Continuous Integration

Tests are designed to be CI/CD friendly:
- No external dependencies required (except training data)
- Isolated test environments
- Deterministic results
- Fast execution (< 5 seconds)

---

## Future Enhancements

1. Add integration tests for FastAPI endpoints
2. Add E2E tests for complete workflows
3. Add performance benchmarking tests
4. Add security tests
5. Increase coverage to 90%+

