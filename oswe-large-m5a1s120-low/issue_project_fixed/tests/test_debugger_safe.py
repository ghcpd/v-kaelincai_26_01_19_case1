import builtins
import logging
from typing import Iterable

import pytest

from fake_useragent import UserAgent


@pytest.fixture()
def ua():
    return UserAgent()


@pytest.mark.parametrize(
    "attr_name, expected",
    [
        ("__iter__", AttributeError),
        ("__len__", AttributeError),
        ("__str__", callable),   # Provided by object
        ("__repr__", callable),  # Provided by object
        ("__dir__", callable),   # Provided by our class
        ("iter", AttributeError),
        ("next", AttributeError),
    ],
)
def test_debugger_special_attrs_do_not_trigger_logs(caplog, ua, attr_name, expected):
    caplog.set_level(logging.ERROR, logger="fake_useragent")

    if expected is AttributeError:
        with pytest.raises(AttributeError):
            getattr(ua, attr_name)
    else:
        val = getattr(ua, attr_name)
        assert expected(val)

    assert not caplog.records


def test_dir_lists_browsers_and_public_members(ua):
    d = dir(ua)
    assert "random" in d
    assert "getBrowser" in d
    # Known browser keys from data
    for key in ua._browser_attr_names:
        assert key in d


def test_iter_and_len_builtins_do_not_invoke_browser_lookup(caplog, ua):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    # The built-in iter() should raise TypeError (since __iter__ is not defined)
    with pytest.raises(TypeError):
        builtins.iter(ua)
    # len() should raise TypeError as well
    with pytest.raises(TypeError):
        builtins.len(ua)
    # No error logs should be emitted
    assert not caplog.records
