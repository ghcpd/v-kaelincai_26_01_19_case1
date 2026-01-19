import logging

import pytest

from fake_useragent import UserAgent


@pytest.fixture()
def ua():
    return UserAgent()


def test_no_error_logs_for_debugger_probe_attrs(caplog, ua):
    # Attributes that debuggers often probe; must not emit error logs
    # Some exist on all objects (e.g., __str__), others should raise AttributeError
    probe_attrs_raise = [
        "iter",
        "__iter__",
        "__len__",
        "keys",
        "items",
        "values",
        "__ipython_canary_method_should_not_exist__",
    ]
    probe_attrs_present = [
        "__str__",
        "__repr__",
        "__dir__",
        "__class__",
    ]

    caplog.set_level(logging.ERROR, logger="fake_useragent")

    for attr in probe_attrs_raise:
        with pytest.raises(AttributeError):
            getattr(ua, attr)

    for attr in probe_attrs_present:
        _ = getattr(ua, attr)  # Should resolve via object, not __getattr__

    # No error logs should be produced for the above accesses
    assert not caplog.records, "Expected no error logs for debugger probe attributes"


def test_error_logs_only_for_plausible_unknown_browsers(caplog, ua):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    # This looks like a plausible browser name (valid identifier) but is unknown
    val = ua.foobrowser  # falls back to random
    assert isinstance(val, str)

    # One log entry should be produced
    assert len(caplog.records) == 1
    rec = caplog.records[0]
    assert "Error occurred during getting browser: foobrowser" in rec.getMessage()


def test_known_browser_error_falls_back_with_log(caplog, ua, monkeypatch):
    # Force a known browser to have empty list to trigger error
    monkeypatch.setitem(ua._browsers, "chrome", [])
    caplog.set_level(logging.ERROR, logger="fake_useragent")

    val = ua.chrome  # should fallback to random with log
    assert isinstance(val, str)

    assert len(caplog.records) == 1
    msg = caplog.records[0].getMessage()
    assert "Error occurred during getting browser: chrome" in msg
