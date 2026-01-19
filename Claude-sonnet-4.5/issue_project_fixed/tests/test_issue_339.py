"""
Test suite for Issue #339 fix.

This test verifies that the bug where debugger attribute access
triggers error messages has been fixed.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

import pytest
import logging
from fake_useragent import UserAgent


class TestIssue339Fix:
    """Tests specifically for Issue #339: Error messages during debugger attribute access."""

    def test_special_attributes_raise_attribute_error(self):
        """
        Test that accessing special Python attributes (dunder methods) raises
        AttributeError instead of being treated as browser names.
        
        This is the core fix for Issue #339. When debuggers inspect objects,
        they access attributes like __iter__, __len__, etc. These should raise
        AttributeError immediately, not trigger browser lookup logic.
        """
        ua = UserAgent()
        
        # Test special attributes that should raise AttributeError
        # Note: Some dunder methods like __class__, __dict__ are defined by Python itself
        # We test ones that are commonly accessed by debuggers but not defined
        special_attrs = [
            '__iter__',
            '__len__',
            '__contains__',
            '__next__',
            '__call__',
            '__enter__',
            '__exit__',
        ]
        
        # Test that these raise AttributeError
        for attr in special_attrs:
            with pytest.raises(AttributeError) as exc_info:
                getattr(ua, attr)
            
            # Verify the error message is correct
            error_msg = str(exc_info.value)
            assert "UserAgent" in error_msg or "FakeUserAgent" in error_msg
            assert attr in error_msg

    def test_private_attributes_raise_attribute_error(self):
        """
        Test that accessing private attributes (starting with _) raises AttributeError.
        """
        ua = UserAgent()
        
        with pytest.raises(AttributeError) as exc_info:
            ua._some_private_attr
        
        assert "_some_private_attr" in str(exc_info.value)

    def test_debugger_inspection_attributes_no_warnings(self, caplog):
        """
        Test that common debugger inspection attributes don't trigger warning logs.
        
        When VS Code debugger steps through code, it may try to access various
        attributes. These should not generate "Error occurred during getting browser"
        warnings.
        """
        ua = UserAgent()
        
        # Set log level to capture warnings
        with caplog.at_level(logging.WARNING):
            # Try to access common debugger inspection attributes
            debugger_attrs = [
                '__iter__',
                '__len__',
                '__str__',  # This might be defined
                '__repr__',  # This might be defined
                '__dir__',
                '__sizeof__',
            ]
            
            for attr in debugger_attrs:
                try:
                    getattr(ua, attr)
                except AttributeError:
                    # Expected for most of these
                    pass
            
            # Check that no "Error occurred during getting browser" warnings were logged
            for record in caplog.records:
                assert "Error occurred during getting browser" not in record.message, \
                    f"Unexpected warning for attribute access: {record.message}"

    def test_valid_browser_names_still_work(self):
        """
        Ensure that the fix doesn't break normal browser name access.
        """
        ua = UserAgent()
        
        # These should all work without errors
        browsers = ['chrome', 'firefox', 'safari', 'edge']
        
        for browser in browsers:
            result = getattr(ua, browser)
            assert isinstance(result, str)
            assert len(result) > 0

    def test_random_still_works(self):
        """
        Ensure that ua.random still works correctly.
        """
        ua = UserAgent()
        
        result = ua.random
        assert isinstance(result, str)
        assert len(result) > 0

    def test_invalid_browser_name_fallback_still_works(self):
        """
        Test that invalid browser names still use the fallback mechanism.
        This ensures we didn't break the existing error handling.
        """
        ua = UserAgent()
        
        # Invalid browser name should return fallback
        result = ua.nonexistentbrowser
        assert isinstance(result, str)
        # Should be the fallback string
        assert "Mozilla" in result

    def test_underscore_prefix_not_treated_as_browser(self, caplog):
        """
        Test that attributes starting with underscore are not treated as browser names.
        """
        ua = UserAgent()
        
        with caplog.at_level(logging.WARNING):
            with pytest.raises(AttributeError):
                ua._test
            
            # Should not log any browser-related warnings
            for record in caplog.records:
                assert "Error occurred during getting browser: _test" not in record.message


class TestDebuggerSafety:
    """Additional tests to ensure the library is safe for debugger usage."""

    def test_hasattr_does_not_trigger_warnings(self, caplog):
        """
        Test that using hasattr() doesn't trigger warnings.
        
        hasattr() is commonly used by debuggers and should not cause issues.
        """
        ua = UserAgent()
        
        with caplog.at_level(logging.WARNING):
            # Check for various attributes
            hasattr(ua, '__iter__')
            hasattr(ua, '__len__')
            hasattr(ua, 'chrome')
            hasattr(ua, 'nonexistent')
            
            # Should have no warnings about browser lookup failures
            warning_count = sum(
                1 for record in caplog.records 
                if "Error occurred during getting browser" in record.message
                and record.levelname == "WARNING"
            )
            
            # Only 'nonexistent' might trigger a warning, but not the special attrs
            assert warning_count <= 1, f"Too many warnings: {[r.message for r in caplog.records]}"

    def test_dir_works_correctly(self):
        """
        Test that dir() works on UserAgent objects.
        """
        ua = UserAgent()
        
        # dir() should work without errors
        attrs = dir(ua)
        
        # Should contain expected attributes
        assert 'chrome' in attrs
        assert 'firefox' in attrs
        assert 'random' in attrs
        assert 'getBrowser' in attrs

    def test_vars_works_correctly(self):
        """
        Test that vars() works on UserAgent objects.
        """
        ua = UserAgent()
        
        # vars() should work without errors
        instance_vars = vars(ua)
        
        # Should contain expected instance variables
        assert 'browsers' in instance_vars
        assert 'fallback' in instance_vars
        assert 'data_browsers' in instance_vars
