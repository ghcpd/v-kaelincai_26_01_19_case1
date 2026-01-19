"""
Fixed version of fake-useragent for issue #339.
"""

from .fake import UserAgent
from .errors import FakeUserAgentError

__all__ = ["UserAgent", "FakeUserAgentError"]
