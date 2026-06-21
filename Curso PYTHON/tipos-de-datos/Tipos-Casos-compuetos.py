<<<<<<< HEAD

#-----------------------------------TIPOS DE DATOS Y SUS CASOS------------------------------------ 


#✅-------------------------------LISTAS-----------------------------
#Se usan corchetes [] para crear una lista
lista=[1, 2, 3, 4, 5,0, "david", True, 3.4,0 ]
print(type(lista)) #esto me dice que el tipo de dato es una lista 

#Se pueden usar funciones para obtener informacion de una lista 
print(len(lista))  #esto me dice la cantidad de elementos de la lista
print(lista.count(1)) #esto me dice la cantidad de veces que se repite un elemento
print(lista.index(1)) #esto me dice la posicion del elemento

#Para acceder a los elementos de una lista se usa su indice [indice] y se pueden usar indices negativos para acceder a los elementos desde el final de la lista, siendo -1 el ultimo elemento
print(lista[3]) #esto me dice el elemento que esta en la posicion 3
print(lista[-1]) #esto me dice el ultimo elemento de la lista 
print(lista[-2]) #esto me dice el penultimo elemento de la lista 

#Puedes cambiar,agregar y eliminar elementos de una lista 
#lista[4] = 10 #esto cambia el elemento que esta en la posicion 4
#print(lista)
#Slicing de listas
#print(lista[1:3]) #esto me dice los elementos que estan en la posicion 1 y 2
#Slicing con pasos
#lista[1:5:2] #esto me dice los elementos que estan en la posicion 1 y 2 con pasos de 2
#Slicing con pasos negativos
#lista[::-1] #esto invierte la lista
#Slicing cada tercer elemento
#lista[::3]
#lista.append(10) #esto agrega el elemento 10 al final de la lista 
#print(lista)
#lista.remove(10) #esto elimina el elemento 10 de la lista
#print(lista)
#lista.clear() #esto elimina todos los elementos de la lista
#print(lista)
#lista.pop() #esto elimina el ultimo elemento de la lista
#print(lista)
#lista.insert(1, 10) #esto agrega el elemento 10 en la posicion 1
#print(lista)
#lista.sort() #esto ordena la lista
#print(lista)
#lista.reverse() #esto invierte la lista
#print(lista)

#LO QUE NO SE PUEDE HACER CON UNA LISTA
#NO se puede crear una lista dentro de una lista❌

#lista1=[1,2,3,4,5,"david",True,3.14, [1,2,3,4,5,"david",True,3.14 ]]
#print(lista1[8])

#Usarla como clave de un diccionario ❌
#diccionario = {lista: "david"} #esto generará un error porque las listas no se pueden usar como claves de un diccionario

#Acceder a un indice que no existe ❌
#print(lista[10]) #esto generará un error porque el indice 10 no existe en la lista

#Garantizar que los datos no sean modificados por error ❌ 
#Al ser mutable, cualquier parte del código puede cambiar la lista sin que te des cuenta:
def funcion_peligrosa(datos):
    datos.append(999)  # modifica la lista original sin avisar
mi_lista = [1, 2, 3]
funcion_peligrosa(mi_lista)
print(mi_lista)  # → [1, 2, 3, 999] 😱 ¡se modificó!

#---------------------------------------TUPLAS------------------------------------------
#Se usan parentesis () para crear una tupla
#Se pueden usar funciones para obtener informacion de una tupla exactamente como el ejemplo de la lista (len, count, index) 
#PERO EXCEPTO LAS QUE MODIFICAN LA TUPLA
#EJEMPLO DE FUNCIONES QUE NO SE PUEDEN USAR: append(), remove(), clear(), pop(), insert(), sort(), reverse(), 
tuplas = (1, 2, 3, 4, 5, "david", True, 3.14 )
print(type(tuplas)) #esto me dice que el tipo de dato es una tupla 
#CASOS 
#tupla[4] = 10 
# esto generará un error porque las tuplas son inmutables


#✅---------------------------------------CONJUNTOS (SET)------------------------------------------
#Se usan llaves {} para crear un conjunto
mi_set = {1, 2, 3, 4, 5, "david", True, 3.14}
print(type(mi_set))

#LO QUE NO SE PUEDE HACER CON UN CONJUNTO

#Acceder por índice ❌ (no tienen orden)
#print(mi_set[0])  # TypeError: 'set' object is not subscriptable

#Hacer slicing ❌
#print(mi_set[1:3])  # TypeError: no se puede rebanar un set

#Contener elementos mutables ❌ (solo acepta inmutables)
#mi_set.add([1,2,3])  # TypeError: unhashable type: 'list'
#mi_set.add({"a":1})  # TypeError: unhashable type: 'dict'

#Tener elementos duplicados ❌ (los ignora automáticamente)
duplicados = {1, 1, 2, 2, 3}
print(duplicados)  # → {1, 2, 3}

#Usarlo como clave de diccionario ❌
#diccionario = {mi_set: "valor"}  # TypeError: unhashable type: 'set'

#Ordenar con .sort() ❌ (no existe ese método)
#mi_set.sort()  # AttributeError: 'set' object has no attribute 'sort'
#Alternativa: sorted(mi_set) → devuelve una LISTA ordenada

#Garantizar un orden específico ❌
#El orden en que se imprimen los elementos puede cambiar cada vez



#✅---------------------------------------DICCIONARIOS------------------------------------------
#Se usan llaves {} con pares clave:valor para crear un diccionario
diccionario = {"nombre": "david", "edad": 20, "activo": True, "promedio": 3.14}
print(type(diccionario))  #esto me dice que el tipo de dato es un diccionario

#Se pueden usar funciones para obtener informacion de un diccionario
print(len(diccionario))  #esto me dice la cantidad de pares clave:valor
print(diccionario.keys())  #esto me muestra todas las claves
print(diccionario.values())  #esto me muestra todos los valores
print(diccionario.items())  #esto me muestra todos los pares clave:valor como tuplas

#Para acceder a los elementos se usa su clave (NO indice numerico)
print(diccionario["nombre"])  #esto me dice el valor de la clave "nombre"
print(diccionario.get("edad"))  #otra forma de acceder, no da error si no existe
print(diccionario.get("telefono", "No existe"))  #si no existe, devuelve un valor por defecto

#Puedes cambiar, agregar y eliminar elementos de un diccionario
#diccionario["edad"] = 25  #esto cambia el valor de la clave "edad"
#print(diccionario)
#diccionario["telefono"] = "123456"  #esto agrega un nuevo par clave:valor
#print(diccionario)
#del diccionario["activo"]  #esto elimina el par con la clave "activo"
#print(diccionario)
#diccionario.pop("promedio")  #esto elimina el par con la clave "promedio" y devuelve su valor
#print(diccionario)
#diccionario.update({"ciudad": "Bogota", "edad": 21})  #esto agrega o actualiza varios pares a la vez
#print(diccionario)
#diccionario.clear()  #esto elimina todos los pares del diccionario
#print(diccionario)

#LO QUE NO SE PUEDE HACER CON UN DICCIONARIO

#Acceder por indice numerico ❌
#print(diccionario[0])  # KeyError: 0 (busca la clave 0, no la posicion 0)

#Usar tipos mutables como clave ❌
#diccionario[[1,2,3]] = "valor"  # TypeError: unhashable type: 'list'
#diccionario[{1,2}] = "valor"  # TypeError: unhashable type: 'set'

#Tener claves duplicadas ❌ (la ultima sobreescribe)
duplicadas = {"a": 1, "a": 2}
print(duplicadas)  # -> {'a': 2}

#Hacer slicing ❌
#print(diccionario["nombre":"edad"])  # TypeError: no se puede rebanar un diccionario

#Ordenar con .sort() ❌ (no existe ese metodo)
#diccionario.sort()  # AttributeError: 'dict' object has no attribute 'sort'
#Alternativa: sorted(diccionario) -> devuelve una LISTA de las claves ordenadas

#Sumar diccionarios con + ❌
#otro = {"x": 1}
#resultado = diccionario + otro  # TypeError: unsupported operand type(s) for +
#Alternativa: diccionario.update(otro) o {**diccionario, **otro}


=======

#-----------------------------------TIPOS DE DATOS Y SUS CASOS------------------------------------ 


#✅-------------------------------LISTAS-----------------------------
#Se usan corchetes [] para crear una lista
lista=[1, 2, 3, 4, 5,0, "david", True, 3.4,0 ]
print(type(lista)) #esto me dice que el tipo de dato es una lista 

#Se pueden usar funciones para obtener informacion de una lista 
print(len(lista))  #esto me dice la cantidad de elementos de la lista
print(lista.count(1)) #esto me dice la cantidad de veces que se repite un elemento
print(lista.index(1)) #esto me dice la posicion del elemento

#Para acceder a los elementos de una lista se usa su indice [indice] y se pueden usar indices negativos para acceder a los elementos desde el final de la lista, siendo -1 el ultimo elemento
print(lista[3]) #esto me dice el elemento que esta en la posicion 3
print(lista[-1]) #esto me dice el ultimo elemento de la lista 
print(lista[-2]) #esto me dice el penultimo elemento de la lista 

#Puedes cambiar,agregar y eliminar elementos de una lista 
#lista[4] = 10 #esto cambia el elemento que esta en la posicion 4
#print(lista)
#Slicing de listas
#print(lista[1:3]) #esto me dice los elementos que estan en la posicion 1 y 2
#Slicing con pasos
#lista[1:5:2] #esto me dice los elementos que estan en la posicion 1 y 2 con pasos de 2
#Slicing con pasos negativos
#lista[::-1] #esto invierte la lista
#Slicing cada tercer elemento
#lista[::3]
#lista.append(10) #esto agrega el elemento 10 al final de la lista 
#print(lista)
#lista.remove(10) #esto elimina el elemento 10 de la lista
#print(lista)
#lista.clear() #esto elimina todos los elementos de la lista
#print(lista)
#lista.pop() #esto elimina el ultimo elemento de la lista
#print(lista)
#lista.insert(1, 10) #esto agrega el elemento 10 en la posicion 1
#print(lista)
#lista.sort() #esto ordena la lista
#print(lista)
#lista.reverse() #esto invierte la lista
#print(lista)

#LO QUE NO SE PUEDE HACER CON UNA LISTA
#NO se puede crear una lista dentro de una lista❌

#lista1=[1,2,3,4,5,"david",True,3.14, [1,2,3,4,5,"david",True,3.14 ]]
#print(lista1[8])

#Usarla como clave de un diccionario ❌
#diccionario = {lista: "david"} #esto generará un error porque las listas no se pueden usar como claves de un diccionario

#Acceder a un indice que no existe ❌
#print(lista[10]) #esto generará un error porque el indice 10 no existe en la lista

#Garantizar que los datos no sean modificados por error ❌ 
#Al ser mutable, cualquier parte del código puede cambiar la lista sin que te des cuenta:
def funcion_peligrosa(datos):
    datos.append(999)  # modifica la lista original sin avisar
mi_lista = [1, 2, 3]
funcion_peligrosa(mi_lista)
print(mi_lista)  # → [1, 2, 3, 999] 😱 ¡se modificó!

#---------------------------------------TUPLAS------------------------------------------
#Se usan parentesis () para crear una tupla
#Se pueden usar funciones para obtener informacion de una tupla exactamente como el ejemplo de la lista (len, count, index) 
#PERO EXCEPTO LAS QUE MODIFICAN LA TUPLA
#EJEMPLO DE FUNCIONES QUE NO SE PUEDEN USAR: append(), remove(), clear(), pop(), insert(), sort(), reverse(), 
tuplas = (1, 2, 3, 4, 5, "david", True, 3.14 )
print(type(tuplas)) #esto me dice que el tipo de dato es una tupla 
#CASOS 
#tupla[4] = 10 
# esto generará un error porque las tuplas son inmutables


#✅---------------------------------------CONJUNTOS (SET)------------------------------------------
#Se usan llaves {} para crear un conjunto
mi_set = {1, 2, 3, 4, 5, "david", True, 3.14}
print(type(mi_set))

#LO QUE NO SE PUEDE HACER CON UN CONJUNTO

#Acceder por índice ❌ (no tienen orden)
#print(mi_set[0])  # TypeError: 'set' object is not subscriptable

#Hacer slicing ❌
#print(mi_set[1:3])  # TypeError: no se puede rebanar un set

#Contener elementos mutables ❌ (solo acepta inmutables)
#mi_set.add([1,2,3])  # TypeError: unhashable type: 'list'
#mi_set.add({"a":1})  # TypeError: unhashable type: 'dict'

#Tener elementos duplicados ❌ (los ignora automáticamente)
duplicados = {1, 1, 2, 2, 3}
print(duplicados)  # → {1, 2, 3}

#Usarlo como clave de diccionario ❌
#diccionario = {mi_set: "valor"}  # TypeError: unhashable type: 'set'

#Ordenar con .sort() ❌ (no existe ese método)
#mi_set.sort()  # AttributeError: 'set' object has no attribute 'sort'
#Alternativa: sorted(mi_set) → devuelve una LISTA ordenada

#Garantizar un orden específico ❌
#El orden en que se imprimen los elementos puede cambiar cada vez



#✅---------------------------------------DICCIONARIOS------------------------------------------
#Se usan llaves {} con pares clave:valor para crear un diccionario
diccionario = {"nombre": "david", "edad": 20, "activo": True, "promedio": 3.14}
print(type(diccionario))  #esto me dice que el tipo de dato es un diccionario

#Se pueden usar funciones para obtener informacion de un diccionario
print(len(diccionario))  #esto me dice la cantidad de pares clave:valor
print(diccionario.keys())  #esto me muestra todas las claves
print(diccionario.values())  #esto me muestra todos los valores
print(diccionario.items())  #esto me muestra todos los pares clave:valor como tuplas

#Para acceder a los elementos se usa su clave (NO indice numerico)
print(diccionario["nombre"])  #esto me dice el valor de la clave "nombre"
print(diccionario.get("edad"))  #otra forma de acceder, no da error si no existe
print(diccionario.get("telefono", "No existe"))  #si no existe, devuelve un valor por defecto

#Puedes cambiar, agregar y eliminar elementos de un diccionario
#diccionario["edad"] = 25  #esto cambia el valor de la clave "edad"
#print(diccionario)
#diccionario["telefono"] = "123456"  #esto agrega un nuevo par clave:valor
#print(diccionario)
#del diccionario["activo"]  #esto elimina el par con la clave "activo"
#print(diccionario)
#diccionario.pop("promedio")  #esto elimina el par con la clave "promedio" y devuelve su valor
#print(diccionario)
#diccionario.update({"ciudad": "Bogota", "edad": 21})  #esto agrega o actualiza varios pares a la vez
#print(diccionario)
#diccionario.clear()  #esto elimina todos los pares del diccionario
#print(diccionario)

#LO QUE NO SE PUEDE HACER CON UN DICCIONARIO

#Acceder por indice numerico ❌
#print(diccionario[0])  # KeyError: 0 (busca la clave 0, no la posicion 0)

#Usar tipos mutables como clave ❌
#diccionario[[1,2,3]] = "valor"  # TypeError: unhashable type: 'list'
#diccionario[{1,2}] = "valor"  # TypeError: unhashable type: 'set'

#Tener claves duplicadas ❌ (la ultima sobreescribe)
duplicadas = {"a": 1, "a": 2}
print(duplicadas)  # -> {'a': 2}

#Hacer slicing ❌
#print(diccionario["nombre":"edad"])  # TypeError: no se puede rebanar un diccionario

#Ordenar con .sort() ❌ (no existe ese metodo)
#diccionario.sort()  # AttributeError: 'dict' object has no attribute 'sort'
#Alternativa: sorted(diccionario) -> devuelve una LISTA de las claves ordenadas

#Sumar diccionarios con + ❌
#otro = {"x": 1}
#resultado = diccionario + otro  # TypeError: unsupported operand type(s) for +
#Alternativa: diccionario.update(otro) o {**diccionario, **otro}


>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
