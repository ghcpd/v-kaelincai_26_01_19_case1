"""
Test suite for debugger-safe attribute access.

This module tests that the FakeUserAgent class properly handles attribute
access patterns that are common in debugger environments and IDEs.

When debuggers step through code, they often introspect objects by accessing
various special attributes. This test suite ensures these accesses don't
trigger unwanted error logs.
"""

import logging
import pytest
import sys
import os

# Add src to path for testing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from fake_useragent import UserAgent, FakeUserAgent


class TestDebuggerSafeAccess:
    """Test that debugger introspection doesn't cause error logs."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    @pytest.mark.parametrize("attr", [
        # Common dunder methods debuggers check
        "__iter__",
        "__next__",
        "__len__",
        "__length_hint__",
        "__str__",
        "__repr__",
        "__format__",
        "__hash__",
        "__bool__",
        "__bytes__",
        # Container methods
        "__contains__",
        "__getitem__",  # Note: This one is actually implemented
        "__setitem__",
        "__delitem__",
        "__reversed__",
        # Comparison methods
        "__lt__",
        "__le__",
        "__eq__",
        "__ne__",
        "__gt__",
        "__ge__",
        # Attribute methods
        "__getattr__",  # Note: This one is actually implemented
        "__setattr__",
        "__delattr__",
        "__dir__",
        # Class-related
        "__class__",
        "__dict__",
        "__doc__",
        "__module__",
        "__slots__",
        "__weakref__",
        # Pickle/copy methods
        "__reduce__",
        "__reduce_ex__",
        "__getstate__",
        "__setstate__",
        "__copy__",
        "__deepcopy__",
        # Context manager methods
        "__enter__",
        "__exit__",
        # Descriptor methods
        "__get__",
        "__set__",
        "__delete__",
        # Async methods
        "__await__",
        "__aiter__",
        "__anext__",
        "__aenter__",
        "__aexit__",
    ])
    def test_dunder_attribute_raises_attribute_error(self, attr):
        """Test that dunder attributes raise AttributeError without error log."""
        with pytest.raises(AttributeError):
            _ = self.ua.__getattr__(attr)
    
    @pytest.mark.parametrize("attr", [
        # Jupyter/IPython special attributes
        "_repr_html_",
        "_repr_json_",
        "_repr_latex_",
        "_repr_markdown_",
        "_repr_pdf_",
        "_repr_png_",
        "_repr_jpeg_",
        "_repr_svg_",
        "_repr_mimebundle_",
        "_ipython_display_",
        "_ipython_canary_method_should_not_exist_",
        # Other internal attributes
        "_private",
        "_internal_state",
        "_cache",
    ])
    def test_single_underscore_attribute_raises_attribute_error(self, attr):
        """Test that single underscore attributes raise AttributeError."""
        with pytest.raises(AttributeError):
            _ = self.ua.__getattr__(attr)
    
    def test_no_error_logs_for_any_underscore_attribute(self, caplog):
        """Comprehensive test that no error logs are generated for underscore attrs."""
        underscore_attrs = [
            "__iter__", "__len__", "__str__", "_repr_html_", "_private",
            "__class__", "__dict__", "_ipython_display_"
        ]
        
        with caplog.at_level(logging.WARNING):
            for attr in underscore_attrs:
                try:
                    _ = self.ua.__getattr__(attr)
                except AttributeError:
                    pass  # Expected
        
        # Check that no browser-related errors were logged
        for record in caplog.records:
            assert "Error occurred during getting browser" not in record.message


class TestIsInternalAttribute:
    """Test the _is_internal_attribute helper method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_dunder_attrs_are_internal(self):
        """Test that dunder attributes are recognized as internal."""
        dunder_attrs = ["__iter__", "__len__", "__str__", "__repr__"]
        for attr in dunder_attrs:
            assert self.ua._is_internal_attribute(attr) is True
    
    def test_single_underscore_attrs_are_internal(self):
        """Test that single underscore attributes are recognized as internal."""
        single_underscore_attrs = ["_private", "_repr_html_", "_cache"]
        for attr in single_underscore_attrs:
            assert self.ua._is_internal_attribute(attr) is True
    
    def test_browser_names_are_not_internal(self):
        """Test that browser names are NOT recognized as internal."""
        browser_names = ["chrome", "firefox", "safari", "edge", "random"]
        for name in browser_names:
            assert self.ua._is_internal_attribute(name) is False
    
    def test_shortcut_names_are_not_internal(self):
        """Test that shortcut names are NOT recognized as internal."""
        shortcuts = ["google", "ff", "ie", "msie"]
        for name in shortcuts:
            assert self.ua._is_internal_attribute(name) is False


class TestDebuggerSimulation:
    """Simulate typical debugger behavior."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.ua = UserAgent()
    
    def test_vscode_debugger_simulation(self, caplog):
        """Simulate VS Code debugger's typical attribute access pattern.
        
        When you hover over or step through a variable in VS Code, it
        accesses various attributes for introspection.
        """
        with caplog.at_level(logging.WARNING):
            # Simulate debugger introspection sequence
            attrs_to_check = [
                '__class__',
                '__dict__',
                '__doc__',
                '__repr__',
                '__str__',
                '_repr_html_',  # Jupyter integration
            ]
            
            for attr in attrs_to_check:
                try:
                    # Direct getattr call - this is what the debugger does
                    getattr(self.ua, attr, None)
                except AttributeError:
                    pass
            
            # After introspection, user actually uses the object
            chrome_ua = self.ua.chrome
            assert chrome_ua is not None
        
        # Verify no warning about "browser" was logged
        for record in caplog.records:
            assert "Error occurred during getting browser" not in record.message
    
    def test_pycharm_debugger_simulation(self, caplog):
        """Simulate PyCharm debugger's typical attribute access pattern."""
        with caplog.at_level(logging.WARNING):
            attrs_to_check = [
                '__len__',
                '__iter__',
                '__contains__',
                '__class__',
            ]
            
            for attr in attrs_to_check:
                try:
                    getattr(self.ua, attr, None)
                except AttributeError:
                    pass
            
            # Normal usage
            firefox_ua = self.ua.firefox
            assert firefox_ua is not None
        
        # Verify no warning about "browser" was logged
        for record in caplog.records:
            assert "Error occurred during getting browser" not in record.message
