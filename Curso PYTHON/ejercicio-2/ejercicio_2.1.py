<<<<<<< HEAD
# Falto el profesor y los alumnos van a armar la clase.

#Funcion para obtener el asistente y al profesor segun la edad

def obtener_compañeros(cantidad_de_compañeros):
    
    #creando la lista con los compañeros
    compañeros = []
    
    #ejecutando un for para pedir informacion de cada compañero
    for i in range(cantidad_de_compañeros):
        nombre = input("Ingrese el nombre del compañero: ")
        edad = int(input("Ingrese la edad del compañero: "))
        compañero = (nombre,edad) 
        
        #agregando la informacion a la lista
        compañeros.append(compañero)
        
    #ordenandolos de menor a mayor segun su edad 
    compañeros.sort(key =lambda x:x [1])

    #compañeros [x] devuelve una tupla con (nombre,edad ) y despues accedemos al nombre 
    #para definir el asistente y al profesor
    asistente = compañeros[0][0]
    profesor = compañeros [-1][0]
    
    #retotamos una tupla
    return asistente,profesor

#desempaquetamos lo que nos retorna la funcion 
asistente,profesor = obtener_compañeros(4)

#mostrando el resultado 
print(f"El profesor es: {profesor} y su asistente es {asistente}")
=======
# Falto el profesor y los alumnos van a armar la clase.

#Funcion para obtener el asistente y al profesor segun la edad

def obtener_compañeros(cantidad_de_compañeros):
    
    #creando la lista con los compañeros
    compañeros = []
    
    #ejecutando un for para pedir informacion de cada compañero
    for i in range(cantidad_de_compañeros):
        nombre = input("Ingrese el nombre del compañero: ")
        edad = int(input("Ingrese la edad del compañero: "))
        compañero = (nombre,edad) 
        
        #agregando la informacion a la lista
        compañeros.append(compañero)
        
    #ordenandolos de menor a mayor segun su edad 
    compañeros.sort(key =lambda x:x [1])

    #compañeros [x] devuelve una tupla con (nombre,edad ) y despues accedemos al nombre 
    #para definir el asistente y al profesor
    asistente = compañeros[0][0]
    profesor = compañeros [-1][0]
    
    #retotamos una tupla
    return asistente,profesor

#desempaquetamos lo que nos retorna la funcion 
asistente,profesor = obtener_compañeros(4)

#mostrando el resultado 
print(f"El profesor es: {profesor} y su asistente es {asistente}")
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
