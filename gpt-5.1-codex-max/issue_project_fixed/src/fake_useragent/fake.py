import random
from typing import Dict, Iterable, List, Optional

from .errors import FakeUserAgentError
from .log import logger
from . import utils


class UserAgent:
    """Generate browser-specific or random user agent strings.

    The original library resolved unknown attributes dynamically which caused
    debuggers to probe attributes like ``iter``/``__iter__`` and emit noisy
    error logs. This implementation explicitly ignores debugger/introspection
    attributes and responds with ``AttributeError`` instead of logging errors.
    """

    def __init__(self, data: Optional[Dict[str, List[str]]] = None) -> None:
        self._browsers: Dict[str, List[str]] = data if data is not None else utils.load_browsers()
        self._all = utils.ensure_non_empty(utils.aggregate(self._browsers))

    def getBrowser(self, browser: Optional[str] = None) -> str:
        """Return a user agent for ``browser`` or a random one when omitted."""
        if browser is None:
            return self.random
        normalized = utils.normalize_browser_name(browser)
        if normalized not in self._browsers:
            raise FakeUserAgentError(f"Unknown browser: {browser}")
        return random.choice(self._browsers[normalized])

    @property
    def random(self) -> str:
        return random.choice(self._all)

    def __getattr__(self, name: str) -> str:
        # Skip debugger/probe attributes without logging noisy errors.
        if utils.is_debugger_attr(name):
            raise AttributeError(name)

        normalized = utils.normalize_browser_name(name)
        if normalized in self._browsers:
            return random.choice(self._browsers[normalized])

        # Mirror original behavior of logging a suppressed error for real
        # unknown browser names while still falling back to a random UA.
        logger.error(
            "Error occurred during getting browser: %s, but was suppressed with fallback.",
            name,
        )
        return self.random

    def __iter__(self):
        # Allow iteration over browser names without hitting __getattr__.
        return iter(self._browsers.items())

    def __len__(self) -> int:
        return len(self._all)

    def __repr__(self) -> str:
        browsers = ", ".join(sorted(self._browsers))
        return f"UserAgent(browsers=[{browsers}])"

    def __str__(self) -> str:
        return self.__repr__()

    def __dir__(self) -> Iterable[str]:
        # Expose default attributes plus browser names for better completion.
        return sorted(set(super().__dir__()) | set(self._browsers.keys()))
