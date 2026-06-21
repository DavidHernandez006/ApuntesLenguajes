<<<<<<< HEAD
#creando mi propia excepcion
class MiExcepcion(Exception):
    def __init__(self, err):
        print(f"Cometiste el siguiente error {err}")
    
#Lanzando mi propia excepcion
#raise MiExcepcion("Error al sumar")

#manejandola
try:  
    raise MiExcepcion("Error al sumar")
except MiExcepcion as e:
=======
#creando mi propia excepcion
class MiExcepcion(Exception):
    def __init__(self, err):
        print(f"Cometiste el siguiente error {err}")
    
#Lanzando mi propia excepcion
#raise MiExcepcion("Error al sumar")

#manejandola
try:  
    raise MiExcepcion("Error al sumar")
except MiExcepcion as e:
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
    print(e)    