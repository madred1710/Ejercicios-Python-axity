from src.Sesion5 import Calculadora

class ProveedorPrecios:
    def precio_de(self, producto: str) -> float:...


class Tienda:
    IVA_VALUE = 0.16

    def __init__(self, proveedor: ProveedorPrecios, calculadora: Calculadora):
        self._proveedor = proveedor
        self._calculadora = calculadora or Calculadora()

    def total_con_iva(self, producto: str, cantidad: int) -> float:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva.")
        precio = self._proveedor.precio_de(producto)
        subtotal = self._calculadora.multiplicar(precio, cantidad)
        iva = self._calculadora.multiplicar(subtotal, self.IVA_VALUE)

        return self._calculadora.sumar(subtotal, iva)
        