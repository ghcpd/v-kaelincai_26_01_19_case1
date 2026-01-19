"""
Basic functionality tests to ensure the fix doesn't break existing features.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

import pytest
from fake_useragent import UserAgent, FakeUserAgent


class TestBasicFunctionality:
    """Test that all basic features still work correctly."""

    def test_create_user_agent(self):
        """Test that UserAgent can be instantiated."""
        ua = UserAgent()
        assert ua is not None

    def test_chrome_property(self):
        """Test that ua.chrome returns a valid user agent string."""
        ua = UserAgent()
        chrome_ua = ua.chrome
        
        assert isinstance(chrome_ua, str)
        assert len(chrome_ua) > 0
        assert "Mozilla" in chrome_ua

    def test_firefox_property(self):
        """Test that ua.firefox returns a valid user agent string."""
        ua = UserAgent()
        firefox_ua = ua.firefox
        
        assert isinstance(firefox_ua, str)
        assert len(firefox_ua) > 0

    def test_safari_property(self):
        """Test that ua.safari returns a valid user agent string."""
        ua = UserAgent()
        safari_ua = ua.safari
        
        assert isinstance(safari_ua, str)
        assert len(safari_ua) > 0

    def test_edge_property(self):
        """Test that ua.edge returns a valid user agent string."""
        ua = UserAgent()
        edge_ua = ua.edge
        
        assert isinstance(edge_ua, str)
        assert len(edge_ua) > 0

    def test_random_property(self):
        """Test that ua.random returns a valid user agent string."""
        ua = UserAgent()
        random_ua = ua.random
        
        assert isinstance(random_ua, str)
        assert len(random_ua) > 0

    def test_random_returns_different_values(self):
        """Test that ua.random returns different values (probabilistically)."""
        ua = UserAgent()
        
        # Get multiple random UAs
        uas = [ua.random for _ in range(10)]
        
        # At least some should be different (very high probability)
        unique_uas = set(uas)
        assert len(unique_uas) > 1

    def test_get_browser_method(self):
        """Test the getBrowser method returns a dict."""
        ua = UserAgent()
        
        chrome_data = ua.getBrowser('chrome')
        
        assert isinstance(chrome_data, dict)
        assert 'useragent' in chrome_data
        assert 'browser' in chrome_data
        assert isinstance(chrome_data['useragent'], str)

    def test_google_alias(self):
        """Test that 'google' is an alias for 'chrome'."""
        ua = UserAgent()
        google_ua = ua.google
        
        assert isinstance(google_ua, str)
        assert len(google_ua) > 0

    def test_ff_alias(self):
        """Test that 'ff' is an alias for 'firefox'."""
        ua = UserAgent()
        ff_ua = ua.ff
        
        assert isinstance(ff_ua, str)
        assert len(ff_ua) > 0

    def test_fallback_mechanism(self):
        """Test that fallback works for invalid browser names."""
        ua = UserAgent()
        
        # Invalid browser name should return fallback
        result = ua.invalidbrowser123
        
        assert isinstance(result, str)
        assert len(result) > 0
        # Default fallback contains Mozilla
        assert "Mozilla" in result

    def test_custom_fallback(self):
        """Test that custom fallback string is used."""
        custom_fallback = "Custom User Agent String"
        ua = UserAgent(fallback=custom_fallback)
        
        # Invalid browser should use custom fallback
        result = ua.invalidbrowser456
        
        assert result == custom_fallback

    def test_no_fallback_raises_error(self):
        """Test that setting fallback=None is not allowed (must be string)."""
        # The library requires fallback to be a string, not None
        # This is enforced by an assertion in __init__
        
        with pytest.raises(AssertionError) as exc_info:
            ua = UserAgent(fallback=None)
        
        assert "fallback must be string" in str(exc_info.value)

    def test_getitem_access(self):
        """Test that dictionary-style access works."""
        ua = UserAgent()
        
        chrome_ua = ua['chrome']
        
        assert isinstance(chrome_ua, str)
        assert len(chrome_ua) > 0

    def test_browser_filter_parameter(self):
        """Test that browser parameter filters correctly."""
        ua = UserAgent(browsers=['chrome'])
        
        # Should get a Chrome user agent
        result = ua.random
        
        assert isinstance(result, str)
        assert len(result) > 0

    @pytest.mark.parametrize("browser", ["chrome", "firefox", "safari", "edge"])
    def test_parametrized_browsers(self, browser):
        """Test multiple browsers with parametrization."""
        ua = UserAgent()
        result = getattr(ua, browser)
        
        assert isinstance(result, str)
        assert len(result) > 0


class TestPropertiesReturningObjects:
    """Test properties that return objects instead of strings."""

    def test_get_chrome_property(self):
        """Test getChrome property."""
        ua = UserAgent()
        chrome_data = ua.getChrome
        
        assert isinstance(chrome_data, dict)
        assert 'useragent' in chrome_data
        assert 'browser' in chrome_data

    def test_get_firefox_property(self):
        """Test getFirefox property."""
        ua = UserAgent()
        firefox_data = ua.getFirefox
        
        assert isinstance(firefox_data, dict)
        assert 'useragent' in firefox_data

    def test_get_safari_property(self):
        """Test getSafari property."""
        ua = UserAgent()
        safari_data = ua.getSafari
        
        assert isinstance(safari_data, dict)
        assert 'useragent' in safari_data

    def test_get_edge_property(self):
        """Test getEdge property."""
        ua = UserAgent()
        edge_data = ua.getEdge
        
        assert isinstance(edge_data, dict)
        assert 'useragent' in edge_data

    def test_get_random_property(self):
        """Test getRandom property."""
        ua = UserAgent()
        random_data = ua.getRandom
        
        assert isinstance(random_data, dict)
        assert 'useragent' in random_data
        assert 'browser' in random_data


class TestAliases:
    """Test that class aliases work correctly."""

    def test_user_agent_alias(self):
        """Test that UserAgent is an alias for FakeUserAgent."""
        assert UserAgent is FakeUserAgent

    def test_both_names_work(self):
        """Test that both UserAgent and FakeUserAgent can be used."""
        ua1 = UserAgent()
        ua2 = FakeUserAgent()
        
        assert type(ua1) == type(ua2)
        assert isinstance(ua1, FakeUserAgent)
        assert isinstance(ua2, UserAgent)
