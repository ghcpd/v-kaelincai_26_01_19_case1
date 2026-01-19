"""
Debugger safety tests.

These tests simulate what happens when a debugger inspects the UserAgent object.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

import pytest
import logging
from fake_useragent import UserAgent


class TestDebuggerInspection:
    """
    Tests simulating debugger behavior when inspecting objects.
    
    Debuggers typically try to access various special attributes to determine
    how to display and interact with objects. These tests ensure that such
    access doesn't trigger spurious error messages.
    """

    def test_common_debugger_attributes(self, caplog):
        """
        Test accessing common attributes that debuggers check.
        
        This simulates what happens when you step through code in VS Code's debugger.
        """
        ua = UserAgent()
        
        # Common attributes debuggers might check
        debugger_checks = [
            '__iter__',      # Is it iterable?
            '__len__',       # Does it have a length?
            '__getitem__',   # Can you index it? (Actually defined, so will work)
            '__contains__',  # Does it support 'in' operator?
            '__call__',      # Is it callable?
            '__enter__',     # Is it a context manager?
            '__exit__',      # Context manager exit
            '__aiter__',     # Async iterator
            '__anext__',     # Async next
        ]
        
        with caplog.at_level(logging.WARNING):
            for attr in debugger_checks:
                try:
                    getattr(ua, attr)
                except (AttributeError, TypeError):
                    # Expected for most of these
                    pass
            
            # The key assertion: no "browser" error messages
            for record in caplog.records:
                # Should not try to look up these special attributes as browsers
                assert not any(
                    dunder in record.message 
                    for dunder in debugger_checks 
                    if "Error occurred during getting browser:" in record.message
                ), f"Unexpected warning: {record.message}"

    def test_repr_and_str_work(self):
        """
        Test that repr() and str() work on UserAgent objects.
        
        Debuggers use these for display.
        """
        ua = UserAgent()
        
        # These should work without raising exceptions
        str_repr = str(ua)
        repr_repr = repr(ua)
        
        # Should return strings
        assert isinstance(str_repr, str)
        assert isinstance(repr_repr, str)

    def test_type_and_isinstance(self):
        """
        Test that type() and isinstance() work correctly.
        
        Debuggers use these for type inspection.
        """
        ua = UserAgent()
        
        # Should work without issues
        assert type(ua).__name__ == 'FakeUserAgent'
        assert isinstance(ua, UserAgent)

    def test_getattr_with_default(self):
        """
        Test that getattr with default value works correctly.
        
        This is a common pattern in defensive programming and debugger tools.
        """
        ua = UserAgent()
        
        # For special attributes, should return default (not trigger browser lookup)
        result = getattr(ua, '__iter__', None)
        assert result is None
        
        # For normal browser names, should work as expected
        result = getattr(ua, 'chrome', None)
        assert isinstance(result, str)
        assert result is not None

    def test_inspect_module_compatibility(self):
        """
        Test that the UserAgent class works with Python's inspect module.
        
        Debuggers often use the inspect module.
        """
        import inspect
        
        ua = UserAgent()
        
        # Should be able to get members
        members = inspect.getmembers(ua)
        assert isinstance(members, list)
        
        # Should be able to check if it's a method/function/class
        assert not inspect.isfunction(ua)
        assert not inspect.ismethod(ua)
        assert inspect.isclass(type(ua))

    def test_attribute_error_message_quality(self):
        """
        Test that AttributeError messages are clear and helpful.
        """
        ua = UserAgent()
        
        with pytest.raises(AttributeError) as exc_info:
            ua.__some_special_method__
        
        error_msg = str(exc_info.value)
        
        # Should mention the class name
        assert 'UserAgent' in error_msg or 'FakeUserAgent' in error_msg
        
        # Should mention the attribute name
        assert '__some_special_method__' in error_msg

    def test_no_warnings_on_instantiation(self, caplog):
        """
        Test that simply creating a UserAgent instance doesn't trigger warnings.
        """
        with caplog.at_level(logging.WARNING):
            ua = UserAgent()
            
            # Should have no warnings
            assert len(caplog.records) == 0

    def test_multiple_attribute_accesses_no_cumulative_warnings(self, caplog):
        """
        Test that multiple attribute accesses don't accumulate warnings.
        
        When stepping through code in a debugger, the same object might be
        inspected multiple times.
        """
        ua = UserAgent()
        
        with caplog.at_level(logging.WARNING):
            # Access the same browser multiple times
            for _ in range(5):
                _ = ua.chrome
            
            # Try to access special attributes multiple times
            for _ in range(5):
                try:
                    getattr(ua, '__iter__')
                except AttributeError:
                    pass
            
            # Should have no warnings about special attributes
            special_attr_warnings = [
                record for record in caplog.records
                if '__iter__' in record.message
            ]
            assert len(special_attr_warnings) == 0


class TestEdgeCases:
    """Test edge cases related to attribute access."""

    def test_double_underscore_prefix_only(self):
        """Test attributes that only start with __ but don't end with __."""
        ua = UserAgent()
        
        # Should raise AttributeError, not try browser lookup
        with pytest.raises(AttributeError):
            ua.__private_attr

    def test_single_underscore_prefix(self):
        """Test attributes starting with single underscore."""
        ua = UserAgent()
        
        # Should raise AttributeError for unknown private attributes
        with pytest.raises(AttributeError):
            ua._private

    def test_underscore_in_middle_of_name(self):
        """Test that underscores in the middle are handled by REPLACEMENTS."""
        ua = UserAgent()
        
        # According to settings.py, underscores are removed
        # So "fire_fox" should become "firefox"
        result = ua.fire_fox
        
        # Should work (treated as firefox after underscore removal)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_empty_attribute_name_protection(self):
        """Test that the fix handles edge cases gracefully."""
        ua = UserAgent()
        
        # Try various edge case attribute names
        # These should either work or raise appropriate errors
        
        # Single character names
        try:
            result = ua.x
            # If it doesn't raise, it should return fallback
            assert isinstance(result, str)
        except AttributeError:
            pass  # Also acceptable

    def test_numeric_attribute_access_pattern(self):
        """Test accessing attributes with patterns that might confuse the logic."""
        ua = UserAgent()
        
        # Attributes starting with underscore should always raise
        with pytest.raises(AttributeError):
            ua._123

    def test_case_sensitivity(self):
        """Test that case handling works correctly."""
        ua = UserAgent()
        
        # Chrome with different cases should work (lowercased internally)
        chrome1 = ua.Chrome
        chrome2 = ua.CHROME
        chrome3 = ua.chrome
        
        # All should return valid strings
        assert isinstance(chrome1, str)
        assert isinstance(chrome2, str)
        assert isinstance(chrome3, str)
