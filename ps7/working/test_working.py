import pytest
from working import convert


def test_normal_times():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"


def test_optional_minutes():
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"


def test_am_pm():
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert convert("12:00 PM to 12:00 AM") == "12:00 to 00:00"
    assert convert("5:00 PM to 9:00 AM") == "17:00 to 09:00"


def test_invalid_hours():
    with pytest.raises(ValueError):
        convert("13:00 PM to 5:00 PM")

    with pytest.raises(ValueError):
        convert("0:00 AM to 5:00 PM")


def test_invalid_minutes():
    with pytest.raises(ValueError):
        convert("9:60 AM to 5:00 PM")

    with pytest.raises(ValueError):
        convert("9:00 AM to 5:60 PM")


def test_invalid_formats():
    with pytest.raises(ValueError):
        convert("9:00 to 5:00")

    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")

    with pytest.raises(ValueError):
        convert("9:00 am to 5:00 pm")
