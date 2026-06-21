<<<<<<< HEAD
animales = ["perro", "gato", "pájaro"]
numeros = [1, 2, 3, 4, 5]

#reccorriendo la lista de animales con un bucle for
for animal in animales:
    print(f"la variable animal contiene: {animal}")
    
#reccorriendo la lista de numeros con un bucle for y multiplicando cada numero por 2
for numero in numeros:
    numero *= 2
    print(f"la variable numero contiene: {numero}")
    
#recorriendo varias listas al mismo tiempo con zip()
for anmial,numero in zip(animales, numeros):
    print(f"el animal es: {anmial} y el numero es: {numero}")
    
#range 
for num in range(1, 10):
    print(f"el numero es: {num}")


#recoreriendo una lista con indices con enumerate()
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]  
    print(f"el indice es: {indice} y el valor es: {valor}")
 
#recorriendo una lista con indices con enumerate() y desempaquetando la tupla
for indice, valor in enumerate(numeros):    
    print(f"el indice es: {indice} y el valor es: {valor}")
    
#usando el for/else en un bucle for para ejecutar un bloque de codigo cuando el bucle termine normalmente
for numero in numeros:
    print(f"el numero es: {numero}")
else:
    print("el bucle ha terminado normalmente")
    
#recorriendo la clave de un diccionario con un bucle for
diccionario = {"nombre": "David", "edad": 30, "ciudad": "Madrid"}
for clave in diccionario:
    print(f"la clave es: {clave}")
          
#recorriendo un diccionario con un bucle for para obtener las claves y los valores
diccionarios = {
    "nombre": "David", 
    "edad": 30, 
    "ciudad": "Madrid"
    }

    
for clave, valor in diccionarios.items():
    print(f"la clave es: {clave} y el valor es: {valor}")
    
#todo lo anterior funciona tambien con listas de tuplas, diccionarios y conjuntos, ya que son iterables
=======
animales = ["perro", "gato", "pájaro"]
numeros = [1, 2, 3, 4, 5]

#reccorriendo la lista de animales con un bucle for
for animal in animales:
    print(f"la variable animal contiene: {animal}")
    
#reccorriendo la lista de numeros con un bucle for y multiplicando cada numero por 2
for numero in numeros:
    numero *= 2
    print(f"la variable numero contiene: {numero}")
    
#recorriendo varias listas al mismo tiempo con zip()
for anmial,numero in zip(animales, numeros):
    print(f"el animal es: {anmial} y el numero es: {numero}")
    
#range 
for num in range(1, 10):
    print(f"el numero es: {num}")


#recoreriendo una lista con indices con enumerate()
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]  
    print(f"el indice es: {indice} y el valor es: {valor}")
 
#recorriendo una lista con indices con enumerate() y desempaquetando la tupla
for indice, valor in enumerate(numeros):    
    print(f"el indice es: {indice} y el valor es: {valor}")
    
#usando el for/else en un bucle for para ejecutar un bloque de codigo cuando el bucle termine normalmente
for numero in numeros:
    print(f"el numero es: {numero}")
else:
    print("el bucle ha terminado normalmente")
    
#recorriendo la clave de un diccionario con un bucle for
diccionario = {"nombre": "David", "edad": 30, "ciudad": "Madrid"}
for clave in diccionario:
    print(f"la clave es: {clave}")
          
#recorriendo un diccionario con un bucle for para obtener las claves y los valores
diccionarios = {
    "nombre": "David", 
    "edad": 30, 
    "ciudad": "Madrid"
    }

    
for clave, valor in diccionarios.items():
    print(f"la clave es: {clave} y el valor es: {valor}")
    
#todo lo anterior funciona tambien con listas de tuplas, diccionarios y conjuntos, ya que son iterables
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
    