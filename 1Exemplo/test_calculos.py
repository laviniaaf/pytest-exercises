import pytest
from calculos import *


def test_soma():
    assert soma(2, 3) == 5
    assert soma(10, 45) == 55

def test_subtracao():
    assert subtracao(5, 3) == 2
    assert subtracao(20, 5) == 15

def test_multiplicacao():
    assert multiplicacao(4, 3) == 12
    assert multiplicacao(5, 5) == 25