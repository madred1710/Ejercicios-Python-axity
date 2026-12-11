import json

def save_data_json(data: dict, filename: str) -> None:
    try:
        path = f"{filename}"
        
        with open(path, 'w') as json_file:
            json.dump(data, json_file, indent=4)
            print(f"Datos guardados en el archivo {filename}")
    except IOError as e:
        print(f"Error al guardar los datos: {e}")
        
def load_data_json(filename: str) -> dict | None:
    try:
        path = f"{filename}"
        
        with open(path, 'r') as json_file:
            data = json.load(json_file)
            return data
    except FileNotFoundError as e:
        print(f"No existe el archivo: {filename}")
    except json.JSONDecodeError as e:
        print(f"JSON invalido en {filename}")
    except OSError as e:
        print(f"Error de E/S en {filename}: {e}")
        return None