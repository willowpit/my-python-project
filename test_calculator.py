from calculator import add, multiply

def test_add_positive():
    assert add(2, 3) == 5

def test_add():
    assert calculator.add(1, 2) == 4

def test_multiply_positive():
    assert multiply(3, 4) == 12

def test_multiply_zero():
    assert multiply(2, 0) == 0