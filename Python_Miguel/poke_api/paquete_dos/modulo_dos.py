import colorama
import logging

logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    filename="app.log"
)

def print_colored_message(message: str, color: str = 'white') ->None:
   colorama.init(autoreset=True)
   
   color_dict = {
       'red': colorama.Fore.RED, 
       'green': colorama.Fore.GREEN,
       'yellow': colorama.Fore.YELLOW,
       'blue': colorama.Fore.BLUE,
       'magenta': colorama.Fore.MAGENTA,
       'cyan': colorama.Fore.CYAN,
       'white': colorama.Fore.WHITE
   }
   
   if color in color_dict:
       print(color_dict[color] + message)
   else:
       print(message)
       
def logger(message: str) -> None:
    logging.info(message)
    
def logger_w(message: str) -> None:
    logging.warning(message)
    
    

  