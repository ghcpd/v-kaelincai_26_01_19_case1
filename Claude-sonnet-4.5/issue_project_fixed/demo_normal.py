"""
Demo script for normal execution.

This demonstrates that the UserAgent library works correctly in normal mode.
No errors should appear when running this script normally.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

print("=" * 70)
print("DEMO: UserAgent - Normal Execution Mode")
print("=" * 70)
print()

print("Creating UserAgent instance...")
ua = UserAgent()
print("✓ UserAgent created successfully")
print()

print("Accessing various browser user agents:")
print("-" * 70)

print(f"\n1. Random user agent:")
print(f"   {ua.random}")

print(f"\n2. Chrome user agent:")
print(f"   {ua.chrome}")

print(f"\n3. Firefox user agent:")
print(f"   {ua.firefox}")

print(f"\n4. Safari user agent:")
print(f"   {ua.safari}")

print(f"\n5. Edge user agent:")
print(f"   {ua.edge}")

print(f"\n6. Using 'google' alias (maps to Chrome):")
print(f"   {ua.google}")

print()
print("-" * 70)
print("✓ All operations completed successfully!")
print("✓ No error messages should appear above")
print("=" * 70)
