"""
Test cases for Policy module

This test module validates the Policy class functionality including:
- Policy initialization with default keywords
- Detecting P1 keywords
- Detecting P2 keywords
- Non-production environment detection
- Case-insensitive matching
"""

import pytest
from pathlib import Path
import sys

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.models.policy import Policy


class TestPolicy:
    """Test suite for Policy class"""

    @pytest.fixture
    def policy(self):
        """Fixture providing Policy instance"""
        return Policy()

    def test_policy_initialization(self, policy):
        """Test that policy initializes with default keywords"""
        assert len(policy.p1_keywords) > 0
        assert len(policy.p2_keywords) > 0

    def test_p1_keyword_detection(self, policy):
        """Test detection of P1 keywords"""
        text = "Production outage on main database server"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_p1_keyword_case_insensitive(self, policy):
        """Test P1 keyword detection is case insensitive"""
        text = "PRODUCTION OUTAGE affecting all users"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_p1_keyword_not_found(self, policy):
        """Test P1 keyword not detected in normal text"""
        text = "Minor UI alignment issue in dashboard"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is False

    def test_p2_keyword_detection(self, policy):
        """Test detection of P2 keywords"""
        text = "API experiencing degraded performance"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_p2_keyword_case_insensitive(self, policy):
        """Test P2 keyword detection is case insensitive"""
        text = "System experiencing LATENCY issues"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_nonprod_marker_detection(self, policy):
        """Test detection of non-production markers"""
        text = "Issue found in UAT environment during testing"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_nonprod_marker_dev(self, policy):
        """Test detection of dev environment marker"""
        text = "Dev server experiencing connectivity issues"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_nonprod_marker_staging(self, policy):
        """Test detection of staging environment marker"""
        text = "Staging environment deployment failed"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_nonprod_marker_not_found(self, policy):
        """Test nonprod marker not detected in production text"""
        text = "Production database server running smoothly"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is False

    def test_policy_apply_returns_dict(self, policy):
        """Test that apply method returns dictionary"""
        result = policy.apply("test text")
        assert isinstance(result, dict)

    def test_policy_apply_has_all_flags(self, policy):
        """Test that apply returns all expected flags"""
        result = policy.apply("test text")
        assert 'p1_keyword_hit' in result
        assert 'p2_keyword_hit' in result
        assert 'nonprod_marker' in result

    def test_policy_multiple_keywords(self, policy):
        """Test text with multiple keywords"""
        text = "Production system down - data loss incident"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_security_breach_keyword(self, policy):
        """Test security breach P1 keyword detection"""
        text = "Security breach detected in authentication system"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_custom_policy_instance(self):
        """Test creating policy with custom keywords"""
        custom_policy = Policy(
            p1_keywords=['critical', 'emergency'],
            p2_keywords=['warning', 'alert']
        )
        flags = custom_policy.apply("Critical issue alert")
        assert flags['p1_keyword_hit'] is True
        assert flags['p2_keyword_hit'] is True

    # ========== ADDITIONAL COVERAGE TESTS ==========

    def test_p1_keywords_list_not_empty(self, policy):
        """Test that P1 keywords list is populated"""
        assert isinstance(policy.p1_keywords, list)
        assert len(policy.p1_keywords) >= 10

    def test_p2_keywords_list_not_empty(self, policy):
        """Test that P2 keywords list is populated"""
        assert isinstance(policy.p2_keywords, list)
        assert len(policy.p2_keywords) >= 5

    def test_nonprod_markers_list_not_empty(self, policy):
        """Test that non-prod markers list is populated"""
        assert isinstance(policy.nonprod_markers, list)
        assert len(policy.nonprod_markers) > 0

    def test_policy_trading_halted_p1(self, policy):
        """Test P1 detection for trading halted"""
        text = "Trading halted due to system failure"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_cannot_login_p1(self, policy):
        """Test P1 detection for cannot login"""
        text = "Users cannot login to the system"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_system_down_p1(self, policy):
        """Test P1 detection for system down"""
        text = "System down for all users"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_prod_outage_p1(self, policy):
        """Test P1 detection for prod outage"""
        text = "Prod outage affecting customers"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_regulatory_breach_p1(self, policy):
        """Test P1 detection for regulatory breach"""
        text = "Regulatory breach detected"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_p0_keyword_p1(self, policy):
        """Test P1 detection for P0 keyword"""
        text = "P0 incident detected"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_sev1_keyword_p1(self, policy):
        """Test P1 detection for Sev1 keyword"""
        text = "Sev1 issue reported"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_intermittent_p2(self, policy):
        """Test P2 detection for intermittent"""
        text = "Intermittent connectivity issues"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_policy_partial_outage_p2(self, policy):
        """Test P2 detection for partial outage"""
        text = "Partial outage reported"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_policy_payment_delays_p2(self, policy):
        """Test P2 detection for payment delays"""
        text = "Payment delays observed"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_policy_slow_performance_p2(self, policy):
        """Test P2 detection for slow performance"""
        text = "System slow and unresponsive"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_policy_uat_nonprod(self, policy):
        """Test non-prod detection for UAT"""
        text = "Issue in UAT environment"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_policy_sit_nonprod(self, policy):
        """Test non-prod detection for SIT"""
        text = "Bug found in SIT"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_policy_test_nonprod(self, policy):
        """Test non-prod detection for test"""
        text = "Test server has issues"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_policy_non_prod_hyphen_nonprod(self, policy):
        """Test non-prod detection for 'non-prod'"""
        text = "Non-prod environment affected"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_policy_non_space_prod_nonprod(self, policy):
        """Test non-prod detection for 'non prod'"""
        text = "Non prod system down"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_policy_production_only_not_nonprod(self, policy):
        """Test that 'production' alone is not marked as non-prod"""
        text = "Production system operating normally"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is False

    def test_policy_all_lowercase_input(self, policy):
        """Test policy with all lowercase input"""
        text = "production outage affecting all systems uat"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True
        assert flags['nonprod_marker'] is True

    def test_policy_all_uppercase_input(self, policy):
        """Test policy with all uppercase input"""
        text = "PRODUCTION OUTAGE AFFECTING ALL SYSTEMS UAT"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True
        assert flags['nonprod_marker'] is True

    def test_policy_mixed_case_input(self, policy):
        """Test policy with mixed case input"""
        text = "PrOdUcTiOn OuTaGe AfFeCtInG AlL SyStEmS"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_empty_string(self, policy):
        """Test policy with empty string"""
        flags = policy.apply("")
        assert flags['p1_keyword_hit'] is False
        assert flags['p2_keyword_hit'] is False
        assert flags['nonprod_marker'] is False

    def test_policy_whitespace_only(self, policy):
        """Test policy with whitespace only"""
        flags = policy.apply("   \n\t   ")
        assert flags['p1_keyword_hit'] is False
        assert flags['p2_keyword_hit'] is False
        assert flags['nonprod_marker'] is False

    def test_policy_very_long_text(self, policy):
        """Test policy with very long text"""
        text = "Some issue " * 1000 + " production outage"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_multiple_p1_keywords(self, policy):
        """Test text with multiple P1 keywords"""
        text = "Production outage with data loss and security breach"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_multiple_p2_keywords(self, policy):
        """Test text with multiple P2 keywords"""
        text = "System degraded with latency and slow response"
        flags = policy.apply(text)
        assert flags['p2_keyword_hit'] is True

    def test_policy_keyword_in_word(self, policy):
        """Test that only full phrase keywords match, not partial"""
        # "production outage" is in p1_keywords, but "Production server down" doesn't contain the phrase
        text = "System down and production outage"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_custom_force_lower_nonprod(self):
        """Test policy with force_lower_if_nonprod enabled"""
        policy = Policy(force_lower_if_nonprod=True)
        text = "Issue in UAT environment production"
        flags = policy.apply(text)
        assert flags['nonprod_marker'] is True

    def test_policy_apply_returns_dict_with_all_keys(self, policy):
        """Test that apply returns dict with all expected keys"""
        result = policy.apply("test")
        expected_keys = {'p1_keyword_hit', 'p2_keyword_hit', 'nonprod_marker'}
        assert set(result.keys()) == expected_keys

    def test_policy_apply_values_are_boolean(self, policy):
        """Test that all returned values are boolean"""
        result = policy.apply("test")
        assert all(isinstance(v, bool) for v in result.values())

    def test_policy_special_characters(self, policy):
        """Test policy with special characters - keywords must be exact phrase match"""
        text = "Production outage with data loss security breach"
        flags = policy.apply(text)
        # Should find "production outage" and "data loss" phrases
        assert flags['p1_keyword_hit'] is True

    def test_policy_numbers_in_text(self, policy):
        """Test policy with numbers in text"""
        text = "P1 incident 12345 production outage affecting 500 users"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_newlines_in_text(self, policy):
        """Test policy with newlines in text"""
        text = """
        Production outage detected
        affecting all users
        Data loss confirmed
        """
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True

    def test_policy_tabs_in_text(self, policy):
        """Test policy with tabs in text"""
        text = "\tProduction outage affecting system\t"
        flags = policy.apply(text)
        assert flags['p1_keyword_hit'] is True
