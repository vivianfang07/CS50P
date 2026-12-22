
from numb3rs import validate


def test_valid_addresses():
    assert validate("1.2.3.4") == True
    assert validate("192.168.1.1") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("10.0.0.1") == True


def test_invalid_addresses():
    assert validate("256.1.2.3") == False
    assert validate("192.168.1") == False
    assert validate("192.168.1.1.1") == False
    assert validate("hello") == False
    assert validate("192.168.1.abc") == False
    assert validate("192.168.-1.1") == False
    assert validate("192.168.1.256") == False
    assert validate("192.168.1.1 ") == False


def test_boundary_values():
    assert validate("255.255.255.255") == True
    assert validate("256.255.255.255") == False
    assert validate("0.0.0.0") == True
