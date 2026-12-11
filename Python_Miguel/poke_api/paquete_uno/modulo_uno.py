import requests
from paquete_dos.modulo_uno import *

def obtener_datos(url: str) -> dict | None:
    try:
        response = requests.get(url)
        return response.json()
    except requests.exceptions.RequestException as e:
        raise DatosPokemonError(f"Error al obtener los datos de la URL {url}")
    except Exception as e:
        print(f"{e}")