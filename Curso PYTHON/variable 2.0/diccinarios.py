<<<<<<< HEAD
#creando diccionarios con dict ()
#diccionario = {} #con llaves: Se le da un valor y una clave
diccionario = dict(nombre="David", edad=30, ciudad="Madrid")
print(diccionario)

#las listas no pueden ser claves de un diccionario, pero las tuplas si pueden ser claves
#Al usar tuplas (clave1, clave2): clave1 y clave2 se convierten en una sola clave
diccionario2 = {("dato1", "dato2"): "valor1", ("dato3", "dato4"): "valor2"}

#las listas [] no pueden ser claves y usamos frozenset para crear un conjunto inmutable que si puede ser clave
diccionario3 = {frozenset(["dato1", "dato2"]): "valor1", frozenset(["dato3", "dato4"]): "valor2"}
print(diccionario2)

#creando un diccionario con  fromkeys() para crear un diccionario a partir de una lista de claves y un valor por defecto
#En este caso el valor por defecto es "desconocido", se puede cambiar
claves = ["nombre", "edad", "ciudad"]  
valor_por_defecto = "desconocido"
diccionario4 = dict.fromkeys(claves, valor_por_defecto)
print(diccionario4)




=======
#creando diccionarios con dict ()
#diccionario = {} #con llaves: Se le da un valor y una clave
diccionario = dict(nombre="David", edad=30, ciudad="Madrid")
print(diccionario)

#las listas no pueden ser claves de un diccionario, pero las tuplas si pueden ser claves
#Al usar tuplas (clave1, clave2): clave1 y clave2 se convierten en una sola clave
diccionario2 = {("dato1", "dato2"): "valor1", ("dato3", "dato4"): "valor2"}

#las listas [] no pueden ser claves y usamos frozenset para crear un conjunto inmutable que si puede ser clave
diccionario3 = {frozenset(["dato1", "dato2"]): "valor1", frozenset(["dato3", "dato4"]): "valor2"}
print(diccionario2)

#creando un diccionario con  fromkeys() para crear un diccionario a partir de una lista de claves y un valor por defecto
#En este caso el valor por defecto es "desconocido", se puede cambiar
claves = ["nombre", "edad", "ciudad"]  
valor_por_defecto = "desconocido"
diccionario4 = dict.fromkeys(claves, valor_por_defecto)
print(diccionario4)




>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
