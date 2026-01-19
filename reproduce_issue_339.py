"""
Reproduce issue #339: Error when stepping through code in debugger

Issue URL: https://github.com/fake-useragent/fake-useragent/issues/339
Created: 2024-07-19
Status: closed
Label: bug

Description:
When stepping through code in a debugger (e.g., VS Code debugger), 
the code triggers an error:
"Error occurred during getting browser: iter, but was suppressed with fallback."

However, when running the same code normally (without debugger), no error occurs.

Expected behavior: No errors should occur whether running normally or debugging
Actual behavior: Errors appear when stepping through code in debugger

NOTE: This script now uses the LOCAL source code from src/ directory
"""

import sys
import os

# Add local src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

print("Issue #339: Testing UserAgent in different execution modes")
print("=" * 70)

print("\nCreating UserAgent instance...")
ua = UserAgent()

print("\nGetting random user agent:")
print(f"ua.random = {ua.random}")

print("\nGetting Chrome user agent:")
print(f"ua.chrome = {ua.chrome}")

print("\nGetting Google user agent:")
print(f"ua.google = {ua.google}")

print("\nGetting Firefox user agent:")
print(f"ua.firefox = {ua.firefox}")

print("\nGetting Safari user agent:")
print(f"ua.safari = {ua.safari}")

print("\n" + "=" * 70)
print("Instructions for reproducing:")
print("1. Run this script normally: python reproduce_issue_339.py")
print("   Expected: No errors")
print("2. Set breakpoints and step through in VS Code debugger")
print("   Expected: 'Error occurred during getting browser: iter' messages")
print("=" * 70)
