from plates import is_valid


def test_length():
    assert is_valid("AB") == True
    assert is_valid("ABC123") == True
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False


def test_first_two_letters():
    assert is_valid("AB12") == True
    assert is_valid("A123") == False
    assert is_valid("1ABC") == False


def test_numbers():
    assert is_valid("CS50") == True
    assert is_valid("ABC123") == True
    assert is_valid("AB012") == False
    assert is_valid("12345") == False


def test_numbers_at_end():
    assert is_valid("CS50") == True
    assert is_valid("CS50P") == False
    assert is_valid("AB1CD") == False


def test_punctuation():
    assert is_valid("AB!23") == False
    assert is_valid("AB 12") == False
    assert is_valid("AB.12") == False


def test_all_letters():
    assert is_valid("HELLO") == True
    assert is_valid("WORLD") == True
