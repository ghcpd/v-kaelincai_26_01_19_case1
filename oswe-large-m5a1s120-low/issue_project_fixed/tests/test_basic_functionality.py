import re

import pytest

from fake_useragent import UserAgent, FakeUserAgentError


@pytest.fixture()
def ua():
    return UserAgent()


def test_random_returns_string(ua):
    value = ua.random
    assert isinstance(value, str)
    assert len(value) > 0


@pytest.mark.parametrize("browser", ["chrome", "firefox", "safari", "edge", "opera"])
def test_known_browser_attributes(ua, browser):
    value = getattr(ua, browser)
    assert isinstance(value, str)
    assert browser in ua._browser_attr_names  # internal cache


@pytest.mark.parametrize(
    "browser",
    ["chrome", "Chrome", "FIREFOX", "SaFaRi"],
)
def test_getBrowser_is_case_insensitive(ua, browser):
    value = ua.getBrowser(browser)
    assert isinstance(value, str)


def test_getBrowser_unknown_raises(ua):
    with pytest.raises(FakeUserAgentError):
        ua.getBrowser("unknown_browser_xyz")


def test_dir_includes_known_browsers(ua):
    items = dir(ua)
    for browser in ua._browser_attr_names:
        assert browser in items
    for public_attr in ("random", "getBrowser"):
        assert public_attr in items


def test_random_aggregates_all_browsers(ua):
    # Ensure random picks from all known browsers by sampling a bit
    seen = set()
    for _ in range(50):
        ua_str = ua.random
        # crude detection by substring tokens
        if "Chrome" in ua_str or "Edg" in ua_str:
            seen.add("chrome")
        if "Firefox" in ua_str:
            seen.add("firefox")
        if "Safari" in ua_str and "Chrome" not in ua_str:
            seen.add("safari")
        if "OPR" in ua_str:
            seen.add("opera")
    # We might not hit all due to randomness, but we expect at least 2 distinct
    assert len(seen) >= 2


def test_attribute_error_for_non_identifier(ua):
    with pytest.raises(AttributeError):
        getattr(ua, "bad-name-with-hyphen")
