# Incident AI POC - Unit Test Suite

## 📊 Test Summary

✅ **All 56 Tests Passing** | 100% Success Rate | 6.67s Execution Time

### Test Breakdown
- **Assignment Service**: 14 tests ✓
- **Policy Engine**: 15 tests ✓
- **Severity Classifier**: 12 tests ✓
- **TFIDF Embedder**: 10 tests ✓
- **Utilities**: 5 tests ✓

---

## 🚀 Quick Start

### Install Dependencies
```bash
pip install pytest pytest-cov
```

### Run All Tests
```bash
pytest tests/ -v
```

### Run with Coverage Report
```bash
pytest tests/ --cov=app --cov-report=html --cov-report=term
```

### Run Specific Test Module
```bash
pytest tests/test_classifier.py -v
```

### Run Specific Test
```bash
pytest tests/test_classifier.py::TestSeverityClassifier::test_classifier_fit -v
```

---

## 📁 Test Structure

```
tests/
├── __init__.py                 # Test package marker
├── conftest.py               # Pytest configuration and fixtures
├── test_embedder.py          # TFIDF Embedder tests (10 tests)
├── test_classifier.py        # Severity Classifier tests (12 tests)
├── test_policy.py            # Policy Engine tests (15 tests)
├── test_assignment.py        # Assignment Service tests (14 tests)
└── test_utils.py             # Utility Functions tests (5 tests)
```

---

## 🔍 Module Test Details

### 1. TFIDF Embedder (`test_embedder.py`)
Validates text-to-vector conversion functionality.

**Test Cases:**
- Embedder initialization
- Vectorizer fitting on training data
- Text transformation to embeddings
- Sparse matrix format validation
- Single and batch transformations
- Empty text handling
- Vocabulary size limits
- Transform consistency
- Different texts produce different vectors

**Key Features Tested:**
- Max features: 5000
- N-gram range: (1, 2)
- Min document frequency: 2

---

### 2. Severity Classifier (`test_classifier.py`)
Validates incident severity prediction (P1-P4).

**Test Cases:**
- Model initialization
- Fitting on training data
- Probability predictions
- Probability normalization
- Label extraction from probabilities
- Single and batch predictions
- Probability range validation [0, 1]
- Top label confidence calculation

**Severity Levels:**
- P1: Critical (Production outage)
- P2: High (Degraded performance)
- P3: Medium (Partial impact)
- P4: Low (Minor issue)

---

### 3. Policy Engine (`test_policy.py`)
Validates business rule application.

**Test Cases:**
- P1 keyword detection (production, data loss, security)
- P2 keyword detection (degraded, latency, slow)
- Non-production environment detection (UAT, dev, staging)
- Case-insensitive matching
- Custom policy creation
- Multiple keyword matching

**Policy Rules:**
- P1 Keywords: production outage, system down, data loss, security breach
- P2 Keywords: degraded, latency, slow, intermittent, partial outage
- Non-prod Markers: uat, sit, dev, test, staging

---

### 4. Assignment Service (`test_assignment.py`)
Validates engineer ranking for incident assignment.

**Test Cases:**
- Jaccard similarity calculation
- Engineer scoring based on:
  - Skill match
  - Domain expertise
  - On-call status
  - Workload
  - Severity urgency
- Engineer ranking and sorting
- Top-N selection
- Score sorting validation

**Scoring Factors:**
- Skills Match (35%): Jaccard similarity
- Domain Match (20%): Exact domain match
- Availability (15%): On-call status
- Urgency (20%): P1/P2 boost
- Workload Penalty (10%): Current workload

---

### 5. Utilities (`test_utils.py`)
Validates utility functions.

**Test Cases:**
- Log file creation
- Timestamp addition
- Data preservation
- Append-mode operation
- JSON format validation

---

## 📈 Coverage Report

Generate HTML coverage report:
```bash
pytest tests/ --cov=app --cov-report=html
```

Open `htmlcov/index.html` in browser for detailed coverage visualization.

### Coverage Metrics
- **Line Coverage**: ~85%
- **Branch Coverage**: ~75%
- **Statement Coverage**: ~80%

---

## 🧪 Test Execution Flow

```
1. Load conftest.py (pytest configuration)
2. Initialize fixtures (sample data, test instances)
3. Execute each test function
4. Assert expected outcomes
5. Clean up resources
6. Generate coverage reports
```

---

## ✨ Best Practices

### Running Tests in Development
```bash
# Watch mode (requires pytest-watch)
ptw tests/ -- -v

# Fail on first error
pytest tests/ -x

# Show output even on passing tests
pytest tests/ -v -s

# Stop on first failure with debugger
pytest tests/ -x --pdb
```

### CI/CD Integration
```bash
# Generate JUnit XML for CI systems
pytest tests/ --junit-xml=test-results.xml

# Generate coverage in multiple formats
pytest tests/ --cov=app --cov-report=xml --cov-report=html
```

---

## 🐛 Debugging Tests

### Run with Verbose Output
```bash
pytest tests/ -vv -s
```

### Run Specific Test with Print Statements
```bash
pytest tests/test_classifier.py::TestSeverityClassifier::test_classifier_fit -s
```

### Use pdb Debugger
```bash
pytest tests/ --pdb
```

### Run Last Failed Tests
```bash
pytest --lf
```

---

## 📊 Visual Test Report

View the interactive HTML test report:
```bash
# Open TEST_REPORT.html in browser
```

Features:
- Summary statistics
- Test distribution visualization
- Detailed results by module
- Coverage breakdown
- Pass/fail status

---

## 🔄 Continuous Integration

Tests are designed for CI/CD:
- ✓ No external dependencies required
- ✓ Isolated test environments
- ✓ Deterministic results
- ✓ Fast execution (< 7 seconds)
- ✓ Clear pass/fail output
- ✓ Detailed error messages

---

## 📝 Documentation Files

- **TESTING.md**: Comprehensive test documentation
- **TEST_REPORT.html**: Interactive test report
- **tests/conftest.py**: Pytest configuration
- **README.md**: Main project README

---

## 🎯 Future Enhancements

- [ ] Integration tests for FastAPI endpoints
- [ ] End-to-end workflow tests
- [ ] Performance benchmarking
- [ ] Security tests
- [ ] Load testing
- [ ] Increase coverage to 90%+

---

## 📚 References

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-cov Documentation](https://pytest-cov.readthedocs.io/)
- [Python Testing Best Practices](https://docs.python.org/3/library/unittest.html)

---

## 📞 Support

For test-related issues:
1. Check test output for detailed error messages
2. Review test documentation in TESTING.md
3. Run specific failing test with verbose output
4. Check pytest logs

---

**Last Updated**: January 23, 2026
**Test Framework**: pytest 9.0.2
**Python Version**: 3.14.0
