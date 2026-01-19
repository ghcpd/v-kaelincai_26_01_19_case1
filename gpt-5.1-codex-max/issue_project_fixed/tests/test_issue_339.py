import logging

import pytest

from fake_useragent import UserAgent


@pytest.fixture()
def ua():
    return UserAgent()


SPECIAL_ATTRS = [
    "iter",
    "len",
    "repr",
    "str",
    "dir",
    "__iter__",
    "__len__",
    "__repr__",
    "__str__",
    "__dir__",
    "__class__",
]


@pytest.mark.parametrize("attr_name", SPECIAL_ATTRS)
def test_debugger_attrs_do_not_log(ua, caplog, attr_name):
    caplog.set_level(logging.ERROR, logger="fake_useragent")

    # Access the attribute; debuggers probe these during single stepping.
    try:
        getattr(ua, attr_name)
    except AttributeError:
        pass

    # No spurious error logs should be recorded for debugger/introspection
    # attribute probes.
    assert not [
        rec
        for rec in caplog.records
        if "Error occurred during getting browser" in rec.getMessage()
    ]


def test_regular_unknown_still_logs_and_falls_back(ua, caplog):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    value = ua.nonexistentbrowser

    assert isinstance(value, str)
    assert any(
        "nonexistentbrowser" in rec.getMessage() for rec in caplog.records
    ), "Unknown browser names should still produce a suppressed log entry"
