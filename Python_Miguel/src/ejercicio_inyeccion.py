from dependency_injector import containers, providers
 
class Logger:
    def info(self, mgs):
        print(f"[INFO] -- {mgs}")
       
 
class Repositorio:
    def guardar(self, data):
        print(f"Imprimiendo datos --- {data}")
       
class ServicioOrden:
    def __init__(self, logger, repo):
        self.logger = logger
        self.repo = repo
       
    def procesar(self):
        self.logger.info("Procesando orden...")
        self.repo.guardar("Guardando")
       
class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    repo = providers.Factory(Repositorio)
    service_orden = providers.Factory(ServicioOrden, repo=repo, logger=logger)
   
 
container_inyector = Container()
 
servicio_orden_inyectado = container_inyector.service_orden()
 
servicio_orden_inyectado.procesar()