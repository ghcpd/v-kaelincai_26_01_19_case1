import re

import pytest

from fake_useragent import FakeUserAgentError, UserAgent


@pytest.fixture()
def ua():
    return UserAgent()


def test_random_returns_string(ua):
    assert isinstance(ua.random, str)
    assert len(ua.random) > 0


@pytest.mark.parametrize("browser", ["chrome", "firefox", "safari", "edge", "opera"])
def test_known_browsers_return_string(ua, browser):
    assert isinstance(getattr(ua, browser), str)


def test_getBrowser_known_and_unknown(ua):
    assert isinstance(ua.getBrowser("chrome"), str)
    with pytest.raises(FakeUserAgentError):
        ua.getBrowser("unknown")


def test_dir_includes_browsers(ua):
    members = dir(ua)
    for expected in ["chrome", "firefox", "safari", "edge", "opera"]:
        assert expected in members


def test_len_counts_all_useragents(ua):
    assert len(ua) >= 5


def test_repr_contains_browser_names(ua):
    text = repr(ua)
    assert re.search(r"chrome", text)
