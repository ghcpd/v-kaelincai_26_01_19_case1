"""
Test suite for Issue #339 fix.

Issue #339: Error occurred during getting browser when stepping through debugger

This test module verifies that the fix for issue #339 works correctly.
The issue was that when stepping through code in a debugger (e.g., VS Code),
the debugger's introspection would access special attributes like __iter__,
causing error messages like:
"Error occurred during getting browser: iter, but was suppressed with fallback."

The fix ensures that:
1. Special/magic attributes (starting with _) raise AttributeError immediately
2. No error logs are generated for these internal attribute accesses
3. Valid browser names continue to work correctly
"""

import logging
import pytest
import sys
import os

# Add src to path for testing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from fake_useragent import UserAgent, FakeUserAgent


class TestIssue339Fix:
    """Test cases specifically for Issue #339 fix."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_iter_attribute_raises_attribute_error(self):
        """Test that accessing __iter__ raises AttributeError without error log.
        
        This was the original issue - debuggers would access __iter__ and
        get an error log about 'iter' not being a valid browser.
        """
        with pytest.raises(AttributeError) as exc_info:
            _ = self.ua.__getattr__('__iter__')
        
        assert "'FakeUserAgent' object has no attribute '__iter__'" in str(exc_info.value)
    
    def test_len_attribute_raises_attribute_error(self):
        """Test that accessing __len__ raises AttributeError."""
        with pytest.raises(AttributeError) as exc_info:
            _ = self.ua.__getattr__('__len__')
        
        assert "__len__" in str(exc_info.value)
    
    def test_str_attribute_raises_attribute_error(self):
        """Test that accessing __str__ raises AttributeError."""
        with pytest.raises(AttributeError) as exc_info:
            _ = self.ua.__getattr__('__str__')
        
        assert "__str__" in str(exc_info.value)
    
    def test_repr_attribute_raises_attribute_error(self):
        """Test that accessing __repr__ raises AttributeError."""
        with pytest.raises(AttributeError) as exc_info:
            _ = self.ua.__getattr__('__repr__')
        
        assert "__repr__" in str(exc_info.value)
    
    def test_class_attribute_raises_attribute_error(self):
        """Test that accessing __class__ via __getattr__ raises AttributeError."""
        with pytest.raises(AttributeError) as exc_info:
            _ = self.ua.__getattr__('__class__')
        
        assert "__class__" in str(exc_info.value)
    
    def test_no_warning_logged_for_dunder_attributes(self, caplog):
        """Test that no warning is logged when accessing dunder attributes.
        
        This is the key test for Issue #339 - the original bug would log
        warning messages when debuggers accessed these attributes.
        """
        with caplog.at_level(logging.WARNING):
            # Access various dunder attributes that debuggers might check
            dunder_attrs = [
                '__iter__', '__len__', '__str__', '__repr__', '__class__',
                '__dict__', '__doc__', '__module__', '__sizeof__',
                '__reduce__', '__reduce_ex__', '__getstate__', '__setstate__',
                '__copy__', '__deepcopy__', '__format__', '__hash__',
                '__bool__', '__contains__', '__reversed__'
            ]
            
            for attr in dunder_attrs:
                try:
                    _ = self.ua.__getattr__(attr)
                except AttributeError:
                    pass  # Expected
        
        # Verify no warning messages were logged
        warning_messages = [r.message for r in caplog.records if r.levelno >= logging.WARNING]
        for msg in warning_messages:
            assert "Error occurred during getting browser" not in msg, \
                f"Unexpected error log found: {msg}"
    
    def test_no_warning_logged_for_single_underscore_attributes(self, caplog):
        """Test that no warning is logged for single underscore attributes.
        
        These are often used by Jupyter notebooks and other tools.
        """
        with caplog.at_level(logging.WARNING):
            single_underscore_attrs = [
                '_repr_html_', '_repr_json_', '_repr_latex_',
                '_repr_markdown_', '_repr_pdf_', '_repr_png_',
                '_ipython_display_', '_ipython_canary_method_should_not_exist_',
                '_private_attr', '_internal'
            ]
            
            for attr in single_underscore_attrs:
                try:
                    _ = self.ua.__getattr__(attr)
                except AttributeError:
                    pass  # Expected
        
        # Verify no warning messages were logged
        warning_messages = [r.message for r in caplog.records if r.levelno >= logging.WARNING]
        for msg in warning_messages:
            assert "Error occurred during getting browser" not in msg, \
                f"Unexpected error log found: {msg}"


class TestIssue339NoRegression:
    """Ensure the fix doesn't break existing functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_chrome_still_works(self):
        """Test that ua.chrome still returns a valid user agent."""
        result = self.ua.chrome
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
        assert "Chrome" in result or "Mozilla" in result
    
    def test_firefox_still_works(self):
        """Test that ua.firefox still returns a valid user agent."""
        result = self.ua.firefox
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_safari_still_works(self):
        """Test that ua.safari still returns a valid user agent."""
        result = self.ua.safari
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_edge_still_works(self):
        """Test that ua.edge still returns a valid user agent."""
        result = self.ua.edge
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_random_still_works(self):
        """Test that ua.random still returns a valid user agent."""
        result = self.ua.random
        assert result is not None
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_getattr_with_chrome(self):
        """Test that __getattr__ with 'chrome' still works."""
        result = self.ua.__getattr__('chrome')
        assert result is not None
        assert isinstance(result, str)
    
    def test_getitem_with_chrome(self):
        """Test that __getitem__ with 'chrome' still works."""
        result = self.ua['chrome']
        assert result is not None
        assert isinstance(result, str)
    
    def test_getBrowser_still_works(self):
        """Test that getBrowser method still works."""
        result = self.ua.getBrowser('chrome')
        assert result is not None
        assert isinstance(result, dict)
        assert 'useragent' in result
        assert 'browser' in result
