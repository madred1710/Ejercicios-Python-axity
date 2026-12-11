class Producto:
    """Clas Producto: Almacena un nombre y precio de un articulo"""

    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        """Getter: Devuelve el valor de precio"""
        return self._precio

    @precio.setter
    def precio(self, precioNuevo: float):
        """Setter: Asigna valor de precio"""
        if precioNuevo <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        self._precio = precioNuevo

    def __str__(self) -> str:  # Sin esto solo te manda la dirección de memoria
        """Convierte a string"""
        return f"Producto:{self.nombre} | {self.precio}"


# Getter y Setter comentario normal
productoRandom = Producto("Coca-Cola", 25)

print(f"Producto : {productoRandom.nombre} con un costo de : {productoRandom.precio}")

productoRandom.nombre = "Laptop"
productoRandom.precio = 3500.25

# Metodos Magicos
print(f"Producto : {productoRandom.nombre} con un costo de : {productoRandom.precio}")

print(f"Metodo Magico: {productoRandom}")

# Herencia

class Animal:
    def hablar(self):
        print("El animal hace un sonido")


class Perro(Animal):
    def hablar(self):
        print("Wof?")


class Gato(Animal):
    def hablar(self):
        print("Miau?")


mascotas: list[Animal] = [Perro(), Gato()]

for mascota in mascotas:
    mascota.hablar()

print("#################################################################")

# Mixin, compartir comportamiento de un método

class Logs:
    def log_data(self, mensaje: str):
        print(f"Ejecución de servicio -{mensaje}")


class Cliente(Logs):
    def ejecutar_proceso(self):
        print("Genera un pago")
        self.log_data("Desde cliente")


class Proveedor(Logs):
    def ejecutar_venta(self):
        print("Procede con algún trigger de BD")
        self.log_data("Desde proveedor")


clienteA = Cliente()
proveedorB = Proveedor()

clienteA.ejecutar_proceso()
proveedorB.ejecutar_venta()

print("#################################################################")


class Motor:
    def __init__(self, tipo: str):
        self.tipo = tipo


class Rueda:
    def __init__(self, tamano: int):
        self.tamano = tamano


class Coche:
    def __init__(self, motor: Motor, ruedas: list[Rueda]):
        self.motor = motor
        self.ruedas = ruedas

    def encender(self, signal: bool):
        if signal:
            print("Auto encendido")
        else:
            print("Apagar el auto")
        # Modificar el encendido del auto


motor = Motor("V6")
lista_ruedas = [Rueda(15), Rueda(15), Rueda(15), Rueda(15)]
carro = Coche(motor, lista_ruedas)
carro.encender(True)

# No se necesita hacer un constructor

from dataclasses import dataclass


@dataclass
class ProductoDto:
    nombre: str
    precio: float


productoDto2 = ProductoDto("Teclado", 450)
print(f"Producto de Dataclass: {productoDto2.nombre}")


# Patrones de diseño
# Singleton-Una sola instancia en nuestra clas

class Singleton:
    _instancia = None

    def __new__(cls, *args, **kwargs):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia


obj1 = Singleton()
obj2 = Singleton()

print(obj1 is obj2)

# Decorator
# Contenedor manual
class Contenedor:
    def __init__(self):
        self._registro = {}

    def registrar(self, nombre: str, proveedor):
        self._registro[nombre] = proveedor

    def resuelve(self, nombre):
        self._registro[nombre]()


class Logger:
    def info(self, mgs):
        print(f"[INFO] -- {mgs}")


class ServicioOrden:
    def __init__(self, logger: Logger):
        self._logger = logger

    def procesar_orden(self, orden_id: int):
        self._logger.info("Procesando orden...")

# Instanciacion

service = ServicioOrden(Logger())

contenedor = Contenedor()
contenedor.registrar("logger", Logger())
contenedor.registrar("service", lambda: ServicioOrden(contenedor.resuelve("Logger")))

LoggerInyecta = contenedor.resuelve("logger")
serviceInyectado = contenedor.resuelve("service")
serviceInyectado2 = contenedor.resuelve("service")
serviceInyectado3 = contenedor.resuelve("service")


from dependency_injector import containers, providers  # type: ignore


class Contenedor:
    def __init__(self):
        self._registro = {}

    def registrar(self, nombre: str, proveedor):
        self._registro[nombre] = proveedor

    def resuelve(self, nombre):
        self._registro[nombre]()


class Logger:
    def info(self, mgs):
        print(f"[INFO] -- {mgs}")


class Repositorio:
    def guardar(self, data):
        print(f"Imprimiendo datos: {data}")


class ServicioOrden:
    def __init__(self, logger: Logger, repo):
        self._logger = logger

    def procesar_orden(self, orden_id: int):
        self._logger.info("Procesando orden...")


class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    repo = providers.Singleton(Repositorio)
    service_orden = providers.Factory(ServicioOrden, repo=repo, logger=logger)


container_inyector = Container()
servicio_orden_inyectado = container_inyector.service_orden()

servicio_orden_inyectado.procesar()


