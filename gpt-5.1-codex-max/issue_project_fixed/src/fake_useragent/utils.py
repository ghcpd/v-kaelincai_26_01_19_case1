import json
import pathlib
from typing import Dict, Iterable, List

from .settings import DATA_PATH, DEBUGGER_ATTRS


def load_browsers(path: pathlib.Path = DATA_PATH) -> Dict[str, List[str]]:
    """Load browser user agents from a JSONL file keyed by browser name.

    The file stores one JSON object per line with keys ``browser`` and
    ``user_agents``. Browser names are normalized to lowercase.
    """
    browsers: Dict[str, List[str]] = {}
    with path.open("r", encoding="utf-8") as fp:
        for line in fp:
            record = json.loads(line)
            name = record["browser"].lower()
            agents = list(record["user_agents"])
            if not agents:
                continue
            browsers[name] = agents
    return browsers


def aggregate(agents: Dict[str, List[str]]) -> List[str]:
    """Flatten browser map to a single list for ``random`` selection."""
    result: List[str] = []
    for values in agents.values():
        result.extend(values)
    return result


def is_debugger_attr(name: str) -> bool:
    """Return True when ``name`` is an attribute typically touched by debuggers.

    This guards the dynamic attribute resolver from treating introspection
    helpers (like ``__iter__`` or ``repr``) as browser names, which would
    otherwise log spurious errors when stepping through code in a debugger.
    """
    return name in DEBUGGER_ATTRS or name.startswith("__")


def normalize_browser_name(name: str) -> str:
    """Normalize browser attribute names to lowercase for lookup."""
    return name.lower()


def ensure_non_empty(items: Iterable[str]) -> List[str]:
    values = list(items)
    if not values:
        raise ValueError("No user agents available")
    return values
