<<<<<<< HEAD


#and: devuelve true si ambas coinciden y false si alguna de las dos es falsa

resultado1 = True and True #devuelve True porque ambas condiciones son verdaderas
resultado2 = True and False #devuelve False porque una de las condiciones es falsa   
resultado3 = False and False #devuelve False porque ambas condiciones son falsas
print(resultado1) #imprime True
print(resultado2) #imprime False
print(resultado3) #imprime False    

#Or: devuelve true si al menos una de las condiciones es verdadera y false si ambas son falsas
resultado4 = True or True #devuelve True porque al menos una de las condiciones es verdadera
resultado5 = True or False #devuelve True porque al menos una de las condiciones es verdadera   

#not: devuelve el valor opuesto al de la condición
resultado6 = not True #devuelve False porque la condición es verdadera y el operador not invierte el resultado
resultado7 = not False #devuelve True porque la condición es falsa y el operador not invierte el resultado
resultado15 = not  (156 <= 500) 
print(resultado15) #imprime false porque 156 es menor o igual a 500 y el operador not invierte el resultado

resultado16= 10/2 == 5 or 5+2 == 10 
print(resultado16) #imprime True porque ambas condiciones son verdaderas y el operador and devuelve True si ambas condiciones son verdaderas








nombre = "David Hernandezz"
contraseña = "1022"
if nombre == "David Hernandez" and contraseña == "1023":
    print("Acceso concedido")
elif nombre == "David Hernandez" or contraseña == "1023":
    print("Acceso concedido con restricciones")
else:
    print("Acceso denegado")


nombre = "David Hernandez"
edad = 18

bienvenido = "¿hola como estas?" 

print(f"hola como estas {nombre} tienes {edad} años")



=======


#and: devuelve true si ambas coinciden y false si alguna de las dos es falsa

resultado1 = True and True #devuelve True porque ambas condiciones son verdaderas
resultado2 = True and False #devuelve False porque una de las condiciones es falsa   
resultado3 = False and False #devuelve False porque ambas condiciones son falsas
print(resultado1) #imprime True
print(resultado2) #imprime False
print(resultado3) #imprime False    

#Or: devuelve true si al menos una de las condiciones es verdadera y false si ambas son falsas
resultado4 = True or True #devuelve True porque al menos una de las condiciones es verdadera
resultado5 = True or False #devuelve True porque al menos una de las condiciones es verdadera   

#not: devuelve el valor opuesto al de la condición
resultado6 = not True #devuelve False porque la condición es verdadera y el operador not invierte el resultado
resultado7 = not False #devuelve True porque la condición es falsa y el operador not invierte el resultado
resultado15 = not  (156 <= 500) 
print(resultado15) #imprime false porque 156 es menor o igual a 500 y el operador not invierte el resultado

resultado16= 10/2 == 5 or 5+2 == 10 
print(resultado16) #imprime True porque ambas condiciones son verdaderas y el operador and devuelve True si ambas condiciones son verdaderas








nombre = "David Hernandezz"
contraseña = "1022"
if nombre == "David Hernandez" and contraseña == "1023":
    print("Acceso concedido")
elif nombre == "David Hernandez" or contraseña == "1023":
    print("Acceso concedido con restricciones")
else:
    print("Acceso denegado")


nombre = "David Hernandez"
edad = 18

bienvenido = "¿hola como estas?" 

print(f"hola como estas {nombre} tienes {edad} años")



>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print((type)(bienvenido))