from paquete_uno import modulo_uno
from paquete_uno import modulo_dos as json_utils
from paquete_dos.modulo_dos import print_colored_message, logger, logger_w
from paquete_dos.modulo_uno import DatosPokemonError

def main():
    
    try:
        result = modulo_uno.obtener_datos("https://pokeapi.co/api/v2/pokemon/1")
        
        if result == 1:
            print_colored_message("Datos obtenidos correctamente", color = 'green')
            print_colored_message(f"Pokemon: {result['name']}", color = 'yellow')
            print_colored_message(f"Altura: {result['height']}", color = 'yellow')
            print_colored_message(f"Peso: {result['weight']}", color = 'yellow')
            
            json_utils.save_data_json(result, 'data.json')
            
            
        load_data = json_utils.load_data_json('data.json')
        
        if load_data:
            print_colored_message("Datos cargados correctamente desde el archivo json", "blue")
            print_colored_message(f"URL de habilidades: {load_data['abilities'][0]['ability']['url']}", color = 'magenta')
            
        logger("La ejecucion fue exitosa")
        logger_w("Cuidado que algo pasa")
        
    except DatosPokemonError as e:
        print_colored_message(f"Error: {e}", color = 'red')
        
if __name__ == "__main__":
    main()
    