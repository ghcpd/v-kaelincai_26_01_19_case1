import logging

import pytest

from fake_useragent import UserAgent


@pytest.fixture()
def ua():
    return UserAgent()


def test_dir_safe(ua, caplog):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    members = dir(ua)
    assert "chrome" in members
    assert not caplog.records


def test_str_and_repr_safe(ua, caplog):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    text = str(ua)
    rtext = repr(ua)
    assert "chrome" in rtext
    assert text == rtext
    assert not caplog.records


def test_iter_safe(ua, caplog):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    items = list(iter(ua))
    assert items
    assert all(isinstance(k, str) for k, _ in items)
    assert not caplog.records


def test_len_safe(ua, caplog):
    caplog.set_level(logging.ERROR, logger="fake_useragent")
    assert len(ua) >= 5
    assert not caplog.records
