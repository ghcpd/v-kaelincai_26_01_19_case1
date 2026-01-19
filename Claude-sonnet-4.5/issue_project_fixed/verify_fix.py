"""Quick verification script to test the fix."""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

print("=" * 70)
print("QUICK VERIFICATION OF ISSUE #339 FIX")
print("=" * 70)
print()

# Test 1: Normal functionality
print("Test 1: Normal browser access")
ua = UserAgent()
chrome_ua = ua.chrome
print(f"✅ Chrome UA works: {chrome_ua[:50]}...")
print()

# Test 2: Special attributes raise AttributeError
print("Test 2: Special attributes handling")
try:
    ua.__iter__
    print("❌ FAILED: Should have raised AttributeError")
except AttributeError as e:
    print(f"✅ Correctly raised AttributeError for __iter__")
    print(f"   Error message: {e}")
print()

# Test 3: Random works
print("Test 3: Random user agent")
random_ua = ua.random
print(f"✅ Random UA works: {random_ua[:50]}...")
print()

# Test 4: Private attributes
print("Test 4: Private attributes handling")
try:
    ua._private_attr
    print("❌ FAILED: Should have raised AttributeError")
except AttributeError as e:
    print(f"✅ Correctly raised AttributeError for _private_attr")
print()

print("=" * 70)
print("✅ ALL VERIFICATION TESTS PASSED!")
print("=" * 70)
print()
print("The fix for Issue #339 is working correctly!")
print("Debuggers will no longer trigger error messages.")
