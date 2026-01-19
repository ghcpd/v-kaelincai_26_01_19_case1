"""
Demo script for debugger testing.

HOW TO TEST THE FIX:
====================

1. Open this file in VS Code
2. Set breakpoints on the lines marked with # BREAKPOINT
3. Press F5 to start debugging
4. Use F10 to step through each line
5. Observe the output - there should be NO error messages about "iter" or other special attributes

EXPECTED BEHAVIOR:
- Before fix: Stepping through code triggers "Error occurred during getting browser: iter" messages
- After fix: No error messages appear, clean execution

The debugger will inspect the 'ua' object multiple times, trying to access
special attributes like __iter__, __len__, etc. The fix ensures these don't
trigger spurious error messages.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

print("=" * 70)
print("DEMO: UserAgent - Debugger Step-Through Test")
print("=" * 70)
print()
print("Instructions:")
print("1. Set breakpoints on lines marked with # BREAKPOINT")
print("2. Press F5 to start debugging")
print("3. Use F10 to step through each line")
print("4. Watch for any error messages in the output")
print()
print("Expected: NO error messages should appear")
print("=" * 70)
print()

print("Creating UserAgent instance...")
ua = UserAgent()  # BREAKPOINT - Set breakpoint here
print("✓ Instance created")
print()

print("Step through the following lines in the debugger:")
print("-" * 70)

# BREAKPOINT - Set breakpoint here and step through
random_ua = ua.random
print(f"Random UA: {random_ua[:50]}...")

# BREAKPOINT - Set breakpoint here and step through
chrome_ua = ua.chrome
print(f"Chrome UA: {chrome_ua[:50]}...")

# BREAKPOINT - Set breakpoint here and step through
firefox_ua = ua.firefox
print(f"Firefox UA: {firefox_ua[:50]}...")

# BREAKPOINT - Set breakpoint here and step through
safari_ua = ua.safari
print(f"Safari UA: {safari_ua[:50]}...")

# BREAKPOINT - Set breakpoint here and step through
edge_ua = ua.edge
print(f"Edge UA: {edge_ua[:50]}...")

print()
print("-" * 70)
print("If you see NO error messages above, the fix is working!")
print("=" * 70)
