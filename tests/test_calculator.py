import pytest
from src.calculator import calculate

def test_addition():
    assert calculate("2+2") == 4

def test_subtraction():
    assert calculate("5-3") == 2

def test_multiplication():
    assert calculate("4*2") == 8

def test_division():
    assert calculate("10/2") == 5

def test_invalid_input():
    with pytest.raises(ValueError):
        calculate("abc")

def test_division_by_zero():
    assert calculate("1/0") == float('inf')

def test_exponentiation():
    assert calculate("2**3") == 8
    assert calculate("3**2") == 9
