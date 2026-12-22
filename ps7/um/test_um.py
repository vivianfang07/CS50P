from um import count


def test_lowercase():
    assert count("um") == 1
    assert count("um um um") == 3


def test_uppercase():
    assert count("UM") == 1
    assert count("Um UM uM") == 3


def test_punctuation():
    assert count("hello, um, world!") == 1
    assert count("um! um? um.") == 3


def test_substrings():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0
    assert count("yummy album umbrella") == 0


def test_mixed_text():
    assert count("Um, thanks for the album. UM!") == 2


def test_empty_string():
    assert count("") == 0
