<<<<<<< HEAD
#conjunto de datos

#lista: es una coleccion de elementos ordenados y mutables
#se representan entre corchetes []
lista = [1, 2, 3, 4, 5,"david", True, 3.14 ]
print(lista[3])

#tupla: es inmutable, no se pueden modificar sus elementos
#se representan entre parentesis ()
tupla = (1, 2, 3, 4, 5,"david", True, 3.14 )
tupla= (1, 55, 3, 4, 5,"david", True, 3.14 )
print(tupla[1 ])    


#conjunto: es una colección de elementos únicos, no ordenados y mutables
#se representan entre llaves {} Y se diferencian del diccionario porque no tienen pares clave-valor y de la lista en que no tienen indices 
conjunto = {1, 2, 3, 4, 5,"david", True, 3.14 }
conjunto.add(10) #agregar un elemento al conjunto
print(conjunto) 

#diccionario: es una colección de pares clave-valor, mutables y ordenados
diccionario = {
    "nombre": "david",
    "edad": "20",
    "ciudad": "Bogota"
}
=======
#conjunto de datos

#lista: es una coleccion de elementos ordenados y mutables
#se representan entre corchetes []
lista = [1, 2, 3, 4, 5,"david", True, 3.14 ]
print(lista[3])

#tupla: es inmutable, no se pueden modificar sus elementos
#se representan entre parentesis ()
tupla = (1, 2, 3, 4, 5,"david", True, 3.14 )
tupla= (1, 55, 3, 4, 5,"david", True, 3.14 )
print(tupla[1 ])    


#conjunto: es una colección de elementos únicos, no ordenados y mutables
#se representan entre llaves {} Y se diferencian del diccionario porque no tienen pares clave-valor y de la lista en que no tienen indices 
conjunto = {1, 2, 3, 4, 5,"david", True, 3.14 }
conjunto.add(10) #agregar un elemento al conjunto
print(conjunto) 

#diccionario: es una colección de pares clave-valor, mutables y ordenados
diccionario = {
    "nombre": "david",
    "edad": "20",
    "ciudad": "Bogota"
}
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(diccionario["edad"]) #acceder al valor de la clave "nombre"