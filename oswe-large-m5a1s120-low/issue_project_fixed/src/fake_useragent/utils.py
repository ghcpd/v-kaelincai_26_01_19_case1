import json
import random
from pathlib import Path
from typing import Dict, List

from .errors import FakeUserAgentError


def load_browsers_jsonl(path: Path) -> Dict[str, List[str]]:
    """
    Load browsers data from a JSON Lines file. Each line should be a JSON object:
    {"browser": "chrome", "user_agents": ["..."]}
    """
    if not path.exists():
        raise FakeUserAgentError(f"Browsers data file not found: {path}")

    browsers = {}
    with path.open("r", encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                raise FakeUserAgentError(
                    f"Invalid JSON on line {lineno} in {path}: {exc}"
                ) from exc
            browser = obj.get("browser")
            uas = obj.get("user_agents") or []
            if not browser or not isinstance(uas, list):
                raise FakeUserAgentError(
                    f"Invalid record on line {lineno} in {path}: {obj}"
                )
            browsers.setdefault(browser.lower(), []).extend(uas)
    if not browsers:
        raise FakeUserAgentError(f"No browsers loaded from {path}")
    return browsers


def pick_random_user_agent(browsers: Dict[str, List[str]]) -> str:
    """Pick a random user agent from all browsers."""
    all_uas = [ua for ua_list in browsers.values() for ua in ua_list]
    if not all_uas:
        raise FakeUserAgentError("No user agents available")
    return random.choice(all_uas)


def pick_random_from_browser(browsers: Dict[str, List[str]], browser: str) -> str:
    """Pick a random user agent for a specific browser key."""
    key = browser.lower()
    if key not in browsers:
        raise FakeUserAgentError(f"Browser '{browser}' not found")
    ua_list = browsers[key]
    if not ua_list:
        raise FakeUserAgentError(f"No user agents for browser '{browser}'")
    return random.choice(ua_list)
