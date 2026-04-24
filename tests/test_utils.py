"""
Test cases for Utils module

This test module validates utility functions including:
- Logging decisions
- File operations
- Error handling
"""

import pytest
import json
import os
from pathlib import Path
import sys
import tempfile

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.utils import log_decision


class TestUtils:
    """Test suite for utility functions"""

    @pytest.fixture
    def sample_record(self):
        """Fixture providing sample decision record"""
        return {
            'type': 'classification',
            'incident_id': 'INC123',
            'severity': 'P1',
            'confidence': 0.95
        }

    def test_log_decision_creates_file(self, sample_record):
        """Test that log_decision creates log file"""
        # Use temporary directory for testing
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'decisions.jsonl')
            
            # Mock the log file path
            import app.utils as utils_module
            original_log_path = utils_module.DECISIONS_LOG
            utils_module.DECISIONS_LOG = log_file
            
            try:
                log_decision(sample_record)
                assert os.path.exists(log_file)
            finally:
                utils_module.DECISIONS_LOG = original_log_path

    def test_log_decision_adds_timestamp(self, sample_record):
        """Test that log_decision adds timestamp to record"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'decisions.jsonl')
            
            import app.utils as utils_module
            original_log_path = utils_module.DECISIONS_LOG
            utils_module.DECISIONS_LOG = log_file
            
            try:
                log_decision(sample_record)
                
                with open(log_file, 'r') as f:
                    logged = json.loads(f.readline())
                    assert 'timestamp' in logged
            finally:
                utils_module.DECISIONS_LOG = original_log_path

    def test_log_decision_preserves_data(self, sample_record):
        """Test that log_decision preserves original data"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'decisions.jsonl')
            
            import app.utils as utils_module
            original_log_path = utils_module.DECISIONS_LOG
            utils_module.DECISIONS_LOG = log_file
            
            try:
                log_decision(sample_record)
                
                with open(log_file, 'r') as f:
                    logged = json.loads(f.readline())
                    assert logged['type'] == sample_record['type']
                    assert logged['incident_id'] == sample_record['incident_id']
                    assert logged['severity'] == sample_record['severity']
            finally:
                utils_module.DECISIONS_LOG = original_log_path

    def test_log_decision_appends_to_file(self, sample_record):
        """Test that log_decision appends instead of overwriting"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'decisions.jsonl')
            
            import app.utils as utils_module
            original_log_path = utils_module.DECISIONS_LOG
            utils_module.DECISIONS_LOG = log_file
            
            try:
                record1 = {'incident_id': 'INC001'}
                record2 = {'incident_id': 'INC002'}
                
                log_decision(record1)
                log_decision(record2)
                
                with open(log_file, 'r') as f:
                    lines = f.readlines()
                    assert len(lines) >= 2
            finally:
                utils_module.DECISIONS_LOG = original_log_path

    def test_log_decision_valid_json(self, sample_record):
        """Test that logged data is valid JSON"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'decisions.jsonl')
            
            import app.utils as utils_module
            original_log_path = utils_module.DECISIONS_LOG
            utils_module.DECISIONS_LOG = log_file
            
            try:
                log_decision(sample_record)
                
                with open(log_file, 'r') as f:
                    for line in f:
                        json.loads(line)  # Should not raise exception
            finally:
                utils_module.DECISIONS_LOG = original_log_path
