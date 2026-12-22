from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("HELLO") == 0


def test_hello_with_name():
    assert value("hello there") == 0
    assert value("Hello, John") == 0


def test_h():
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("Hi") == 20
    assert value("How are you?") == 20


def test_other_greetings():
    assert value("good morning") == 100
    assert value("What's up?") == 100
    assert value("welcome") == 100


def test_empty_string():
    assert value("") == 100
