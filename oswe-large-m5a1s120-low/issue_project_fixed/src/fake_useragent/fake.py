from __future__ import annotations

import re
from typing import Dict, Iterable, List, Optional

from .errors import FakeUserAgentError
from .log import get_logger
from .settings import BROWSERS_JSONL, DEBUGGER_PROBE_ATTRS
from .utils import load_browsers_jsonl, pick_random_from_browser, pick_random_user_agent


_VALID_ATTR_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
_BASE_OBJECT_ATTRS = set(dir(object()))  # baseline attributes to ignore


class UserAgent:
    """
    UserAgent provider with attr access (e.g., ua.chrome) and safe debugger behavior.

    Fixes issue #339: Avoid spurious error logs when debuggers probe magic/protocol attrs
    such as `iter` / `__iter__`, `__len__`, etc. We now distinguish between
    *plausible browser names* and *introspection-only* attribute accesses.
    """

    def __init__(self, data_path: Optional[str] = None):
        self._logger = get_logger()
        path = BROWSERS_JSONL if data_path is None else data_path
        self._browsers: Dict[str, List[str]] = load_browsers_jsonl(path)

        # Cache set of known browser attribute names for quick membership checks
        self._browser_attr_names = {k for k in self._browsers.keys()}

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------
    @property
    def random(self) -> str:
        return pick_random_user_agent(self._browsers)

    def getBrowser(self, browser: str) -> str:
        """
        Retrieve a random user agent string for the given browser name
        (case-insensitive). Raises FakeUserAgentError if browser is unknown.
        """
        return pick_random_from_browser(self._browsers, browser)

    # ------------------------------------------------------------------
    # Attribute access (chrome, firefox, etc.)
    # ------------------------------------------------------------------
    def __getattr__(self, name: str) -> str:
        """
        Map attribute access to browser names while being debugger-safe.

        Behaviour:
        - If `name` corresponds to a known browser key (case-insensitive), return UA.
        - If `name` looks like a Python protocol/magic/introspection attribute
          (dunder, debugger probes, not a valid identifier), raise AttributeError
          quietly (no logging, no fallback).
        - If `name` is an unknown *plausible* browser name, log once and fall back
          to `random` (retaining backwards compatibility with existing behavior).
        """

        # 1) Ignore dunder/protocol/debugger probe attributes to avoid noisy logs
        if self._should_ignore_attr(name):
            raise AttributeError(name)

        # 2) Resolve to browser if known
        key = name.lower()
        if key in self._browser_attr_names:
            try:
                return self.getBrowser(key)
            except FakeUserAgentError:
                # Known browser but no data -> log & fallback
                self._logger.error(
                    "Error occurred during getting browser: %s, but was suppressed with fallback.",
                    name,
                    exc_info=True,
                )
                return self.random

        # 3) Unknown attribute: decide if it's plausible as browser name
        if not _VALID_ATTR_RE.match(name):
            # Not even a valid identifier; treat as missing attribute silently
            raise AttributeError(name)

        # 4) Unknown but plausibly a browser. Preserve legacy behavior: log + fallback
        self._logger.error(
            "Error occurred during getting browser: %s, but was suppressed with fallback.",
            name,
        )
        return self.random

    def __dir__(self) -> Iterable[str]:
        """Expose known browsers and public API for better introspection."""
        # Built-in dir entries + known browser names + public methods/properties
        base_dir = set(super().__dir__())
        base_dir.update(self._browser_attr_names)
        base_dir.update({"random", "getBrowser"})
        return sorted(base_dir)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _should_ignore_attr(self, name: str) -> bool:
        """
        Return True if attribute access should *not* be treated as a browser lookup.

        This includes:
        - Dunder attributes ("__xyz__")
        - Known debugger/introspection probe attributes
        - Attributes already present on the instance/class (to avoid recursion)
        """
        if not isinstance(name, str):
            return True

        # Dunder magic methods / protocol hooks
        if name.startswith("__") and name.endswith("__"):
            return True

        # Built-in/object attributes (e.g., __str__, __repr__, __class__)
        if name in _BASE_OBJECT_ATTRS:
            return True

        # Known debugger probe attributes (includes some non-dunder names like "iter")
        if name in DEBUGGER_PROBE_ATTRS:
            return True

        # Generic prefixes used by IPython/Jupyter/Rich pretty-printers
        if name.startswith("_repr_") or name.startswith("_ipython_"):
            return True

        # Avoid intercepting actual attributes defined on the object/class
        cls = type(self)
        if name in self.__dict__ or hasattr(cls, name):
            return True

        return False
