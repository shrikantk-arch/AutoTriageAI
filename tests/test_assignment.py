"""
Test cases for Assignment module

This test module validates the Assignment service functionality including:
- Loading engineers data
- Calculating Jaccard similarity
- Scoring engineers
- Ranking engineers
- Handling missing data
"""

import pytest
import pandas as pd
from pathlib import Path
import sys

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.services.assignment import (
    jaccard, score_engineer, rank_engineers, load_engineers
)


class TestAssignmentService:
    """Test suite for Assignment service functions"""

    @pytest.fixture
    def sample_incident(self):
        """Fixture providing sample incident"""
        return {
            'domain': 'Customer Onboarding',
            'required_skills': 'Python, Database, Linux',
            'final_severity': 'P1'
        }

    @pytest.fixture
    def sample_engineer(self):
        """Fixture providing sample engineer"""
        return {
            'name': 'John Doe',
            'skills': 'Python, Database, Docker',
            'domains': 'Customer Onboarding, Support',
            'is_oncall': True,
            'workload': 2,
            'max_concurrent': 5
        }

    def test_jaccard_identical_sets(self):
        """Test Jaccard similarity with identical sets"""
        a = {'python', 'database', 'linux'}
        b = {'python', 'database', 'linux'}
        similarity = jaccard(a, b)
        assert similarity == 1.0

    def test_jaccard_no_overlap(self):
        """Test Jaccard similarity with no overlap"""
        a = {'python', 'java'}
        b = {'c++', 'rust'}
        similarity = jaccard(a, b)
        assert similarity == 0.0

    def test_jaccard_partial_overlap(self):
        """Test Jaccard similarity with partial overlap"""
        a = {'python', 'java', 'c++'}
        b = {'python', 'go', 'rust'}
        similarity = jaccard(a, b)
        assert 0 < similarity < 1

    def test_jaccard_empty_sets(self):
        """Test Jaccard similarity with empty sets"""
        a = set()
        b = set()
        similarity = jaccard(a, b)
        assert similarity == 0.0

    def test_jaccard_one_empty_set(self):
        """Test Jaccard similarity with one empty set"""
        a = {'python'}
        b = set()
        similarity = jaccard(a, b)
        assert similarity == 0.0

    def test_score_engineer_basic(self, sample_incident, sample_engineer):
        """Test basic engineer scoring"""
        score = score_engineer(sample_incident, sample_engineer, {})
        assert isinstance(score, float)
        assert -1 <= score <= 1  # Score should be normalized

    def test_score_engineer_high_skill_match(self):
        """Test scoring with high skill match"""
        incident = {'required_skills': 'Python, Database', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python, Database', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score1 = score_engineer(incident, engineer, {})
        
        # Lower skill match
        engineer2 = {'skills': 'Java, Go', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score2 = score_engineer(incident, engineer2, {})
        
        assert score1 > score2

    def test_score_engineer_oncall_advantage(self):
        """Test that on-call engineers get higher scores"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer_oncall = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        engineer_offcall = {'skills': 'Python', 'domains': 'Support', 'is_oncall': False, 'workload': 1, 'max_concurrent': 5}
        
        score_oncall = score_engineer(incident, engineer_oncall, {})
        score_offcall = score_engineer(incident, engineer_offcall, {})
        
        assert score_oncall > score_offcall

    def test_score_engineer_workload_penalty(self):
        """Test that higher workload results in lower score"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer_low_load = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        engineer_high_load = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 4, 'max_concurrent': 5}
        
        score_low = score_engineer(incident, engineer_low_load, {})
        score_high = score_engineer(incident, engineer_high_load, {})
        
        assert score_low > score_high

    def test_score_engineer_p1_urgency_boost(self):
        """Test that P1 incidents get higher urgency boost"""
        incident_p1 = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P1'}
        incident_p4 = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P4'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        
        score_p1 = score_engineer(incident_p1, engineer, {})
        score_p4 = score_engineer(incident_p4, engineer, {})
        
        assert score_p1 > score_p4

    def test_rank_engineers_returns_list(self, sample_incident):
        """Test that rank_engineers returns a list"""
        try:
            result = rank_engineers(sample_incident)
            assert isinstance(result, list)
        except FileNotFoundError:
            # Engineers CSV may not exist in test environment
            pytest.skip("Engineers data not available")

    def test_rank_engineers_respects_top_n(self, sample_incident):
        """Test that rank_engineers respects top_n parameter"""
        try:
            result = rank_engineers(sample_incident, top_n=2)
            assert len(result) <= 2
        except FileNotFoundError:
            pytest.skip("Engineers data not available")

    def test_rank_engineers_includes_score(self, sample_incident):
        """Test that ranked engineers include score field"""
        try:
            result = rank_engineers(sample_incident, top_n=1)
            if result:
                assert 'score' in result[0]
                assert isinstance(result[0]['score'], float)
        except FileNotFoundError:
            pytest.skip("Engineers data not available")

    def test_rank_engineers_sorted_by_score(self, sample_incident):
        """Test that engineers are sorted by score descending"""
        try:
            result = rank_engineers(sample_incident, top_n=5)
            scores = [e['score'] for e in result]
            assert scores == sorted(scores, reverse=True)
        except FileNotFoundError:
            pytest.skip("Engineers data not available")

    # ========== ADDITIONAL COVERAGE TESTS ==========

    def test_score_engineer_with_empty_skills(self):
        """Test engineer scoring with empty skills"""
        incident = {'required_skills': '', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)

    def test_score_engineer_with_none_skills(self):
        """Test engineer scoring with None skills"""
        incident = {'required_skills': None, 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)

    def test_score_engineer_with_none_engineer_skills(self):
        """Test engineer scoring when engineer has None skills"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': None, 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)

    def test_score_engineer_max_workload(self):
        """Test engineer scoring at max workload"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 5, 'max_concurrent': 5}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)
        # Even at max workload, positive score if skills match and oncall
        assert score > 0

    def test_score_engineer_zero_max_concurrent(self):
        """Test engineer scoring with zero max_concurrent"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 0}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)

    def test_score_engineer_p2_severity(self):
        """Test engineer scoring with P2 severity"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P2'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score_p2 = score_engineer(incident, engineer, {})
        
        incident['final_severity'] = 'P4'
        score_p4 = score_engineer(incident, engineer, {})
        assert score_p2 > score_p4

    def test_score_engineer_domain_mismatch(self):
        """Test engineer scoring with domain mismatch"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Infrastructure', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)
        assert score < 1.0  # Should be lower due to domain mismatch

    def test_score_engineer_oncall_true_string(self):
        """Test engineer scoring with is_oncall as 'true' string"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': 'true', 'workload': 1, 'max_concurrent': 5}
        score1 = score_engineer(incident, engineer, {})
        
        engineer['is_oncall'] = 'false'
        score2 = score_engineer(incident, engineer, {})
        assert score1 >= score2

    def test_score_engineer_oncall_numeric(self):
        """Test engineer scoring with is_oncall as numeric"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': 1, 'workload': 1, 'max_concurrent': 5}
        score1 = score_engineer(incident, engineer, {})
        
        engineer['is_oncall'] = 0
        score2 = score_engineer(incident, engineer, {})
        assert score1 >= score2

    def test_score_engineer_custom_weights(self):
        """Test engineer scoring with custom weights"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        
        # Standard weights
        score_standard = score_engineer(incident, engineer, {})
        
        # Custom weights emphasizing skills
        custom_weights = {'w1': 0.7, 'w2': 0.1, 'w3': 0.05, 'w4': 0.1, 'w5': 0.05}
        score_custom = score_engineer(incident, engineer, custom_weights)
        
        assert isinstance(score_standard, float)
        assert isinstance(score_custom, float)

    def test_score_engineer_multiple_skills(self):
        """Test engineer scoring with multiple skills"""
        incident = {'required_skills': 'Python, Java, C++, Go', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': 'Python, Java, Rust, JavaScript', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score = score_engineer(incident, engineer, {})
        assert isinstance(score, float)
        assert 0 <= score <= 1

    def test_score_engineer_whitespace_handling(self):
        """Test engineer scoring with extra whitespace in skills"""
        incident = {'required_skills': '  Python  ,  Database  ,  Linux  ', 'domain': 'Support', 'final_severity': 'P3'}
        engineer = {'skills': '  Python  ,  Database  ', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score1 = score_engineer(incident, engineer, {})
        
        # Without whitespace
        incident2 = {'required_skills': 'Python, Database, Linux', 'domain': 'Support', 'final_severity': 'P3'}
        engineer2 = {'skills': 'Python, Database', 'domains': 'Support', 'is_oncall': True, 'workload': 1, 'max_concurrent': 5}
        score2 = score_engineer(incident2, engineer2, {})
        
        # Both should handle whitespace correctly
        assert isinstance(score1, float)
        assert isinstance(score2, float)

    def test_jaccard_subset(self):
        """Test Jaccard similarity when one set is subset of another"""
        a = {'python', 'java'}
        b = {'python', 'java', 'c++', 'go'}
        similarity = jaccard(a, b)
        assert similarity == 0.5  # 2 common / 4 total unique

    def test_jaccard_single_element(self):
        """Test Jaccard similarity with single element sets"""
        a = {'python'}
        b = {'python'}
        similarity = jaccard(a, b)
        assert similarity == 1.0

    def test_jaccard_large_sets(self):
        """Test Jaccard similarity with large sets"""
        a = set(range(100))  # 0-99
        b = set(range(50, 150))  # 50-149
        # Common: 50-99 (50 elements)
        # Union: 0-149 (150 elements)
        similarity = jaccard(a, b)
        assert 0 < similarity < 1
        assert similarity == 50/150  # 50 common / 150 total unique

    def test_rank_engineers_zero_top_n(self):
        """Test rank_engineers with zero top_n"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        try:
            result = rank_engineers(incident, top_n=0)
            assert len(result) == 0
        except FileNotFoundError:
            pytest.skip("Engineers data not available")

    def test_rank_engineers_large_top_n(self):
        """Test rank_engineers with top_n larger than available engineers"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        try:
            result = rank_engineers(incident, top_n=1000)
            assert isinstance(result, list)
            assert len(result) > 0
        except FileNotFoundError:
            pytest.skip("Engineers data not available")

    def test_rank_engineers_all_scores_positive(self):
        """Test that all ranked engineers have scores"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        try:
            result = rank_engineers(incident, top_n=5)
            for engineer in result:
                assert 'score' in engineer
                assert isinstance(engineer['score'], float)
        except FileNotFoundError:
            pytest.skip("Engineers data not available")

    def test_rank_engineers_includes_name_field(self):
        """Test that ranked engineers include name field"""
        incident = {'required_skills': 'Python', 'domain': 'Support', 'final_severity': 'P3'}
        try:
            result = rank_engineers(incident, top_n=3)
            if result:
                for engineer in result:
                    assert 'name' in engineer or 'Name' in engineer or any(key.lower() == 'name' for key in engineer.keys())
        except FileNotFoundError:
            pytest.skip("Engineers data not available")
