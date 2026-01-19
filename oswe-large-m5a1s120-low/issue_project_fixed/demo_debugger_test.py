"""
Use this script to manually verify debugger behavior (issue #339).

Steps:
1. Set breakpoints on each `print` line below.
2. Start debugging (F5 in VS Code).
3. Step over each line (F10) and observe the Debug Console.
4. Expectation: **no** "Error occurred during getting browser" messages should appear.
"""

import sys
from pathlib import Path

# Ensure local src/ is used even if global fake-useragent is installed
sys.path.insert(0, str(Path(__file__).parent / "src"))

from fake_useragent import UserAgent

ua = UserAgent()

print("Random:", ua.random)  # breakpoint here
print("Chrome:", ua.chrome)  # breakpoint here
print("Firefox:", ua.firefox)  # breakpoint here
print("Safari:", ua.safari)  # breakpoint here
print("Edge:", ua.edge)  # breakpoint here

# Also simulate debugger probing special attributes
try:
    getattr(ua, "iter")
except AttributeError:
    pass

try:
    getattr(ua, "__iter__")
except AttributeError:
    pass

print("Debugger probe attributes handled safely.")
