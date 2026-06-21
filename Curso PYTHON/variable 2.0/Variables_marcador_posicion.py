<<<<<<< HEAD
# Se utiliza para dar como resultado una variable temporal comunmente utilizada para un codigo en especifico y que no cambia a la variable original
#Se usa un guion bajo simple como nombre de variable_:
#ejemplo de uso:
lista = [1,2,3,4,5,6,7,8,9,10]
for _ in lista:
    print("*")
#Se puede usar con cualquier tipo de dato:
lista_2 = ["hola", "mundo", "python", "123", "456", "789", "10"]
for _ in lista_2:
    print(_)

#Se puede usar con cualquier tipo de dato:
lista_3 = ["hola", "mundo", "python", "123", "456", "789", "10"]
for _ in lista_3:
    print(_)

#uso de multiple guiones bajos simples con multiples valores
_ ,_ ,_ ,middle ,_ ,_ ,_ = ["hola", "mundo", "python", "123", "456", "789", "10"]
print(_)   
print(middle)

#ejemplo practico

first,_,middle,_,last = [10,20,30,40,50]
for _ in [first,_,middle,_,last]:
    print("iteration")
print(f"first:{first}")
print(f"middle:{middle}")
print(f"last:{last}")


=======
# Se utiliza para dar como resultado una variable temporal comunmente utilizada para un codigo en especifico y que no cambia a la variable original
#Se usa un guion bajo simple como nombre de variable_:
#ejemplo de uso:
lista = [1,2,3,4,5,6,7,8,9,10]
for _ in lista:
    print("*")
#Se puede usar con cualquier tipo de dato:
lista_2 = ["hola", "mundo", "python", "123", "456", "789", "10"]
for _ in lista_2:
    print(_)

#Se puede usar con cualquier tipo de dato:
lista_3 = ["hola", "mundo", "python", "123", "456", "789", "10"]
for _ in lista_3:
    print(_)

#uso de multiple guiones bajos simples con multiples valores
_ ,_ ,_ ,middle ,_ ,_ ,_ = ["hola", "mundo", "python", "123", "456", "789", "10"]
print(_)   
print(middle)

#ejemplo practico

first,_,middle,_,last = [10,20,30,40,50]
for _ in [first,_,middle,_,last]:
    print("iteration")
print(f"first:{first}")
print(f"middle:{middle}")
print(f"last:{last}")


>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
