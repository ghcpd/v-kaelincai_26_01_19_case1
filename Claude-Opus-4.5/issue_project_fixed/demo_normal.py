"""
Demo script for normal execution of FakeUserAgent.

This script demonstrates the basic usage of the FakeUserAgent library
and verifies that the Issue #339 fix doesn't break normal functionality.

Run this script normally (not in debugger) to verify basic functionality:
    python demo_normal.py

Expected output: User agent strings for various browsers, no error messages.
"""

import sys
import os

# Add local src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

print("=" * 70)
print("FakeUserAgent Demo - Normal Execution")
print("Issue #339 Fix Verification")
print("=" * 70)

print("\n1. Creating UserAgent instance...")
ua = UserAgent()
print("   ✓ UserAgent instance created successfully")

print("\n2. Getting random user agent:")
print(f"   ua.random = {ua.random}")

print("\n3. Getting Chrome user agent:")
print(f"   ua.chrome = {ua.chrome}")

print("\n4. Getting Firefox user agent:")
print(f"   ua.firefox = {ua.firefox}")

print("\n5. Getting Safari user agent:")
print(f"   ua.safari = {ua.safari}")

print("\n6. Getting Edge user agent:")
print(f"   ua.edge = {ua.edge}")

print("\n7. Using bracket notation:")
print(f"   ua['chrome'] = {ua['chrome']}")

print("\n8. Using getBrowser method:")
browser_info = ua.getBrowser('firefox')
print(f"   ua.getBrowser('firefox') = ")
print(f"      browser: {browser_info.get('browser')}")
print(f"      version: {browser_info.get('version')}")
print(f"      useragent: {browser_info.get('useragent')[:60]}...")

print("\n9. Using shortcuts:")
print(f"   ua.google = {ua.google}")
print(f"   ua.ff = {ua.ff}")

print("\n" + "=" * 70)
print("✅ All operations completed successfully!")
print("   No error messages should appear above.")
print("=" * 70)
