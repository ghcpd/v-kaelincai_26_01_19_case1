"""
Test suite for basic FakeUserAgent functionality.

This module tests the core functionality of the FakeUserAgent library
to ensure that the Issue #339 fix doesn't break any existing features.
"""

import pytest
import sys
import os

# Add src to path for testing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from fake_useragent import UserAgent, FakeUserAgent, FakeUserAgentError


class TestBasicBrowserAccess:
    """Test basic browser user agent access."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_chrome_property(self):
        """Test the chrome property returns a valid user agent."""
        result = self.ua.chrome
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_firefox_property(self):
        """Test the firefox property returns a valid user agent."""
        result = self.ua.firefox
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_safari_property(self):
        """Test the safari property returns a valid user agent."""
        result = self.ua.safari
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_edge_property(self):
        """Test the edge property returns a valid user agent."""
        result = self.ua.edge
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_random_property(self):
        """Test the random property returns a valid user agent."""
        result = self.ua.random
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_ff_alias(self):
        """Test the ff alias for firefox."""
        result = self.ua.ff
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_googlechrome_alias(self):
        """Test the googlechrome alias for chrome."""
        result = self.ua.googlechrome
        assert result is not None
        assert isinstance(result, str)


class TestGetAttrAccess:
    """Test __getattr__ access to browsers."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_getattr_chrome(self):
        """Test __getattr__ access to chrome."""
        result = self.ua.__getattr__('chrome')
        assert result is not None
        assert isinstance(result, str)
    
    def test_getattr_firefox(self):
        """Test __getattr__ access to firefox."""
        result = self.ua.__getattr__('firefox')
        assert result is not None
        assert isinstance(result, str)
    
    def test_getattr_random(self):
        """Test __getattr__ access to random."""
        result = self.ua.__getattr__('random')
        assert result is not None
        assert isinstance(result, str)
    
    def test_getattr_google_shortcut(self):
        """Test __getattr__ access using 'google' shortcut for chrome."""
        result = self.ua.__getattr__('google')
        assert result is not None
        assert isinstance(result, str)
    
    def test_getattr_ff_shortcut(self):
        """Test __getattr__ access using 'ff' shortcut for firefox."""
        result = self.ua.__getattr__('ff')
        assert result is not None
        assert isinstance(result, str)


class TestGetItemAccess:
    """Test __getitem__ (bracket) access to browsers."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_getitem_chrome(self):
        """Test bracket access to chrome."""
        result = self.ua['chrome']
        assert result is not None
        assert isinstance(result, str)
    
    def test_getitem_firefox(self):
        """Test bracket access to firefox."""
        result = self.ua['firefox']
        assert result is not None
        assert isinstance(result, str)
    
    def test_getitem_random(self):
        """Test bracket access to random."""
        result = self.ua['random']
        assert result is not None
        assert isinstance(result, str)


class TestGetBrowserMethod:
    """Test the getBrowser method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_getBrowser_chrome(self):
        """Test getBrowser returns a dict for chrome."""
        result = self.ua.getBrowser('chrome')
        assert result is not None
        assert isinstance(result, dict)
        assert 'useragent' in result
        assert 'browser' in result
        assert 'version' in result
    
    def test_getBrowser_firefox(self):
        """Test getBrowser returns a dict for firefox."""
        result = self.ua.getBrowser('firefox')
        assert result is not None
        assert isinstance(result, dict)
        assert 'useragent' in result
    
    def test_getBrowser_random(self):
        """Test getBrowser returns a dict for random."""
        result = self.ua.getBrowser('random')
        assert result is not None
        assert isinstance(result, dict)
        assert 'useragent' in result
    
    def test_getChrome_property(self):
        """Test getChrome property."""
        result = self.ua.getChrome
        assert result is not None
        assert isinstance(result, dict)
        assert 'useragent' in result
    
    def test_getFirefox_property(self):
        """Test getFirefox property."""
        result = self.ua.getFirefox
        assert result is not None
        assert isinstance(result, dict)
        assert 'useragent' in result
    
    def test_getRandom_property(self):
        """Test getRandom property."""
        result = self.ua.getRandom
        assert result is not None
        assert isinstance(result, dict)


class TestCaseInsensitivity:
    """Test that browser names are case-insensitive."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_chrome_lowercase(self):
        """Test lowercase 'chrome'."""
        result = self.ua['chrome']
        assert result is not None
    
    def test_chrome_uppercase(self):
        """Test uppercase 'CHROME'."""
        result = self.ua['CHROME']
        assert result is not None
    
    def test_chrome_mixed_case(self):
        """Test mixed case 'Chrome'."""
        result = self.ua['Chrome']
        assert result is not None


class TestFallbackBehavior:
    """Test fallback behavior when browser is not found."""
    
    def test_fallback_for_unknown_browser(self):
        """Test that unknown browser returns fallback."""
        ua = UserAgent()
        # Access an unknown browser that's not a special attribute
        result = ua['unknownbrowser123']
        assert result is not None
        assert isinstance(result, str)
        # Should return the fallback
        assert "Mozilla" in result
    
    def test_fallback_must_be_string(self):
        """Test that fallback parameter must be a string."""
        # The library requires fallback to be a string
        # Passing None should raise AssertionError
        with pytest.raises(AssertionError):
            UserAgent(fallback=None)


class TestClassAliases:
    """Test class aliases."""
    
    def test_useragent_is_fakeuseragent(self):
        """Test that UserAgent is an alias for FakeUserAgent."""
        assert UserAgent is FakeUserAgent
    
    def test_both_classes_work(self):
        """Test that both class names work."""
        ua1 = UserAgent()
        ua2 = FakeUserAgent()
        
        assert ua1.chrome is not None
        assert ua2.chrome is not None


class TestInitParameters:
    """Test initialization parameters."""
    
    def test_custom_browsers(self):
        """Test custom browsers list."""
        ua = UserAgent(browsers=['chrome'])
        result = ua.chrome
        assert result is not None
    
    def test_custom_fallback(self):
        """Test custom fallback string."""
        custom_fallback = "Custom User Agent String"
        ua = UserAgent(fallback=custom_fallback)
        # Access unknown browser to get fallback
        result = ua['unknownbrowser123']
        assert result == custom_fallback
    
    def test_browsers_as_string(self):
        """Test browsers parameter as string."""
        ua = UserAgent(browsers='chrome')
        result = ua.chrome
        assert result is not None
