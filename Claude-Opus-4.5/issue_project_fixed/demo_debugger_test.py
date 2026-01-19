"""
Demo script for testing FakeUserAgent in a debugger environment.

Issue #339 Fix Verification Script

PURPOSE:
    This script is specifically designed to be run in a debugger (e.g., VS Code)
    to verify that Issue #339 has been fixed.

BEFORE THE FIX:
    When stepping through this code in a debugger, you would see error messages like:
    "Error occurred during getting browser: iter, but was suppressed with fallback."
    
    This happened because the debugger's introspection accessed attributes like
    __iter__, __len__, etc., which were incorrectly treated as browser names.

AFTER THE FIX:
    Stepping through this code in a debugger should show NO error messages.
    The debugger can introspect the UserAgent object without triggering warnings.

HOW TO TEST:
    1. Open this file in VS Code
    2. Set a breakpoint on the line: ua = UserAgent()
    3. Press F5 to start debugging (or Run > Start Debugging)
    4. Use F10 (Step Over) or F11 (Step Into) to step through each line
    5. Observe the Debug Console - there should be NO error messages
    6. Hover over the 'ua' variable to inspect it - no errors should appear

EXPECTED BEHAVIOR:
    - Each step should execute cleanly
    - No "Error occurred during getting browser" messages
    - User agent strings are printed normally
    - Debugger variable inspection works without warnings
"""

import sys
import os

# Add local src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

# ============================================================
# SET A BREAKPOINT ON THE LINE BELOW AND STEP THROUGH THE CODE
# ============================================================

print("Starting debugger test...")

# Create UserAgent instance
# Hover over 'ua' after this line to trigger debugger introspection
ua = UserAgent()

# Access various browser user agents
# Each of these should work without error messages
chrome_ua = ua.chrome
print(f"Chrome: {chrome_ua[:50]}...")

firefox_ua = ua.firefox
print(f"Firefox: {firefox_ua[:50]}...")

safari_ua = ua.safari
print(f"Safari: {safari_ua[:50]}...")

random_ua = ua.random
print(f"Random: {random_ua[:50]}...")

# Test bracket notation
bracket_ua = ua['edge']
print(f"Edge (bracket): {bracket_ua[:50]}...")

# Test getBrowser method
browser_info = ua.getBrowser('chrome')
print(f"getBrowser: {browser_info.get('browser')} v{browser_info.get('version')}")

print("\n" + "=" * 50)
print("✅ Debugger test complete!")
print("If you see this message and NO error messages above,")
print("then Issue #339 has been fixed successfully.")
print("=" * 50)
