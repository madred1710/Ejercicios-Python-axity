from unittest.mock import Mock
import pytest
 
from src.Sesion5 import Calculadora
from src.Tienda import Tienda
 
 
class ProveedorFalso:
    def __init__(self, precios: dict[str, float]):
        self._precios = precios
 
    def precio_de(self, producto: str) -> float:
        return self._precios[producto]
 
 
@pytest.fixture
def tienda():
    return Tienda(ProveedorFalso({"lapiz": 10.0}))
 
 
def test_total_con_iva(tienda):
    # 2 lápices a 10 = 20; IVA 16% = 3.2; total = 23.2
    assert tienda.total_con_iva("lapiz", 2) == pytest.approx(23.2)
 
 
def test_cantidad_invalida(tienda):
    with pytest.raises(ValueError):
        tienda.total_con_iva("lapiz", 0)
 
 
def test_tienda_delega_en_la_calculadora():
    calc_falsa = Mock(spec=Calculadora)
    calc_falsa.multiplicar.return_value = 20.0
    calc_falsa.sumar.return_value = 23.2
 
    tienda = Tienda(ProveedorFalso({"lapiz": 10.0}), calculadora=calc_falsa)
    resultado = tienda.total_con_iva("lapiz", 2)
 
    calc_falsa.multiplicar.assert_any_call(10.0, 2)
    assert resultado == 23.2
 
 