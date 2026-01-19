"""Simple helper file to retrieve the version."""

try:
    from importlib import metadata

    __version__ = metadata.version("fake-useragent")
except ImportError:
    __version__ = "1.5.1"
