
from src.calculator import Calculator

calc = Calculator()

def test_add_success():
    result = calc.add(2, 3)
    assert result == 5

def test_subtract_success():
    result = calc.subtract(5,3)
    assert result == 2


def test_multiply_success():
    result = calc.multiply(2, 3)
    assert result == 6

def test_divide_success():
    result = calc.divide(6, 3)
    assert result == 2

def test_divide_by_zero():
    result = calc.divide(6, 0)

def test_continuous_calculation():
    assert calc.add(5) == 5
    assert calc.multiply(2) == 10
    assert calc.subtract(3) == 7
    calc.clear()
    assert calc.value == 0

