import pytest
from src.Sesion5 import Calculadora

@pytest.fixture
def calc():
    return Calculadora()

def test_sumar(calculadora):
    assert calculadora.sumar(3, 5) == 8
    
def test_restar(calculadora):
    assert calculadora.restar(5, 3) == 2
    
def test_multiplicar(calculadora):
    assert calculadora.multiplicar(3, 5) == 15