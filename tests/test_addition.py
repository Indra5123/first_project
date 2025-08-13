import pytest
from app import Calculator
obj = Calculator(x= 10, y= 2)

def test_add():
    expected_result = 12
    actual_result = obj.addition()
    assert expected_result == actual_result