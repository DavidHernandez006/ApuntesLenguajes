<<<<<<< HEAD
#creando una lista con list

lista = list([1, 2, 3, 4, 5,"david", True, 3.14 ])
print(lista) #imprime la lista completa

#devuelve la cantidad de elementos que tiene la lista
print(len(lista)) #imprime 8 porque la lista tiene 8 elementos

#redondear numeros con round
numero = 3.141592653589793
numero_redondeado = round(numero, 2) #redondea el numero a 2 decimales
print(numero_redondeado) #imprime 3.14 porque redondea el numero a 2 decimales
#que hace un valor ndigits negativo?
numero_redondeado = round(numero, -1) #redondea el numero a la decena mas cercana
print(numero_redondeado) #imprime 3.14 porque redondea el numero a la decena mas cercana

#agrega un elemento al final de la lista
lista.append("2022")

print(lista) #imprime la lista completa con el nuevo elemento agregado al final

#agrega un elemento en una posición especifica de la lista
nombre = ["Davidhernandez", 29, 22.2]
nombre.insert(2, "w") #agrega un espacio en la posición 5 de la cadena
print(nombre) #imprime la lista completa con el nuevo elemento agregado en la posición especifica


#agregando varios elementos a la lista con extend
nombre.extend([10, 20, 30])  
print(nombre) #imprime la lista completa con los nuevos elementos agregados al final  

#eliminar un elemento de la lista con remove
nombre.remove("w") #elimina el elemento "w" de la lista 
print(nombre) #imprime la lista completa sin el elemento "w"

#eliminar un elemento de la lista con pop
nombre.pop(2) #elimina el elemento en la posición 2 de la lista         
print(nombre) #imprime la lista completa sin el elemento en la posición 2

#eliminar un elemento de la lista con del
del nombre[0] #elimina el elemento en la posición 0 de la lista
print(nombre) #imprime la lista completa sin el elemento en la posición 0

#eliminar un elemento de la lista con clear
nombre.clear() #elimina todos los elementos de la lista 

#ordenar una lista con sort
numeros = [5, 2, 9, 1, 3]   
numeros.sort() #ordena la lista de menor a mayor
print(numeros) #imprime la lista ordenada

#ordenar a la inversa 
numeros.sort(reverse=True) #ordena la lista de mayor a menor
print(numeros) #imprime la lista ordenada de mayor a menor    

#set elimina duplicados de una lista y interseccion de dos listas
lista2 = [2,3,4,2,3,1,2]
lista1= [1,2,3,3,7,6,3]
comunes = set(lista1) & set(lista2) #elimina duplicados e interseccion

print(comunes)
=======
#creando una lista con list

lista = list([1, 2, 3, 4, 5,"david", True, 3.14 ])
print(lista) #imprime la lista completa

#devuelve la cantidad de elementos que tiene la lista
print(len(lista)) #imprime 8 porque la lista tiene 8 elementos

#redondear numeros con round
numero = 3.141592653589793
numero_redondeado = round(numero, 2) #redondea el numero a 2 decimales
print(numero_redondeado) #imprime 3.14 porque redondea el numero a 2 decimales
#que hace un valor ndigits negativo?
numero_redondeado = round(numero, -1) #redondea el numero a la decena mas cercana
print(numero_redondeado) #imprime 3.14 porque redondea el numero a la decena mas cercana

#agrega un elemento al final de la lista
lista.append("2022")

print(lista) #imprime la lista completa con el nuevo elemento agregado al final

#agrega un elemento en una posición especifica de la lista
nombre = ["Davidhernandez", 29, 22.2]
nombre.insert(2, "w") #agrega un espacio en la posición 5 de la cadena
print(nombre) #imprime la lista completa con el nuevo elemento agregado en la posición especifica


#agregando varios elementos a la lista con extend
nombre.extend([10, 20, 30])  
print(nombre) #imprime la lista completa con los nuevos elementos agregados al final  

#eliminar un elemento de la lista con remove
nombre.remove("w") #elimina el elemento "w" de la lista 
print(nombre) #imprime la lista completa sin el elemento "w"

#eliminar un elemento de la lista con pop
nombre.pop(2) #elimina el elemento en la posición 2 de la lista         
print(nombre) #imprime la lista completa sin el elemento en la posición 2

#eliminar un elemento de la lista con del
del nombre[0] #elimina el elemento en la posición 0 de la lista
print(nombre) #imprime la lista completa sin el elemento en la posición 0

#eliminar un elemento de la lista con clear
nombre.clear() #elimina todos los elementos de la lista 

#ordenar una lista con sort
numeros = [5, 2, 9, 1, 3]   
numeros.sort() #ordena la lista de menor a mayor
print(numeros) #imprime la lista ordenada

#ordenar a la inversa 
numeros.sort(reverse=True) #ordena la lista de mayor a menor
print(numeros) #imprime la lista ordenada de mayor a menor    

#set elimina duplicados de una lista y interseccion de dos listas
lista2 = [2,3,4,2,3,1,2]
lista1= [1,2,3,3,7,6,3]
comunes = set(lista1) & set(lista2) #elimina duplicados e interseccion

print(comunes)
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
