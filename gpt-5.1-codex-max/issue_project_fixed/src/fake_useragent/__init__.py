"""Lightweight fake-useragent fork with debugger-safe attribute access.

Exposes :class:`UserAgent` for generating browser user agent strings.
"""
from .fake import UserAgent
from .errors import FakeUserAgentError

__all__ = ["UserAgent", "FakeUserAgentError"]
