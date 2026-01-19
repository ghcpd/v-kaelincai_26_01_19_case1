import sys
from pathlib import Path

# Ensure local src/ is used even if global fake-useragent is installed
sys.path.insert(0, str(Path(__file__).parent / "src"))

from fake_useragent import UserAgent

if __name__ == "__main__":
    ua = UserAgent()
    print("Random:", ua.random)
    print("Chrome:", ua.chrome)
    print("Firefox:", ua.firefox)
    print("Safari:", ua.safari)
    print("Edge:", ua.edge)
