<<<<<<< HEAD
#creando una funcion simplre
def saludar():
    print("hola, bienvenido a mi programa")
saludar() #llamando a la funcion para que se ejecute

#crear una funcion que tenga parametros
def saludar(nombre):
    print(f"hola {nombre}, bienvenido a mi programa")

saludar("toño")  # llamando a la funcion con un argumento

def saludar(nombre,sexo):
    sexo = sexo.lower() #convertir el valor de sexo a minusculas para evitar errores
    if sexo == "masculino":
        adjetivo = "hombre"
        print(f"hola {nombre}, eres un {adjetivo}")
    elif sexo == "femenino":
        adjetivo = "mujer"
        print(f"hola {nombre}, eres una {adjetivo}")
    else:
        print(f"hola {nombre}, no has especificado tu sexo")
        
        

saludar("toño", "masculino") # llamando a la funcion con dos argumentos
saludar("maria", "femenino") # llamando a la funcion con dos argumentos
saludar("alex", "otro") # llamando a la funcion con dos argumentos

#creando una contraseña random 
#se define una variable  (numerico) y se agrega una variable de caracteres para recorrer la linea y
#utizar esos caracteres luego se agrega una variable en entero para recorrer los indices donde simpre va arrancar con el primer indice (0)
#se definen variables(c1,c2,c3) para utilizar la cadena de texto(caracteres) y recorrerla 
def generar_contaseña(num):
    caracteres = "kjqwfkjqwfqwf"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 3
  
    contraseña = f"{caracteres[c1]}{caracteres[c2]}{caracteres[c3]}{num*2}"
    print(contraseña)
    
generar_contaseña(55)

#Creando una funcion que nos retorne valores
def generar_contaseña(num):
    caracteres = "kjqwfkjqwfqwf"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 3
  
    contraseña = f"{caracteres[c1]}{caracteres[c2]}{caracteres[c3]}{num*2}"
    print(contraseña)
    return contraseña
    
pasword = generar_contaseña(55)
frase = f"tu contraseña nueva es {pasword}"

#se muestra la contraseña retornada (pasword) y (el primer valor) de la variable num anteriormente definida
#desempaquetando la funcion 
pasword,primer_numero = generar_contaseña (55)

#mostrando los resultados obtenidos y los datos utilizados para obtenerlo 
print(f"Tu contraseña nueva es: {pasword}")
print(f"El numero utilizado para crearla fue : {primer_numero}")
=======
#creando una funcion simplre
def saludar():
    print("hola, bienvenido a mi programa")
saludar() #llamando a la funcion para que se ejecute

#crear una funcion que tenga parametros
def saludar(nombre):
    print(f"hola {nombre}, bienvenido a mi programa")

saludar("toño")  # llamando a la funcion con un argumento

def saludar(nombre,sexo):
    sexo = sexo.lower() #convertir el valor de sexo a minusculas para evitar errores
    if sexo == "masculino":
        adjetivo = "hombre"
        print(f"hola {nombre}, eres un {adjetivo}")
    elif sexo == "femenino":
        adjetivo = "mujer"
        print(f"hola {nombre}, eres una {adjetivo}")
    else:
        print(f"hola {nombre}, no has especificado tu sexo")
        
        

saludar("toño", "masculino") # llamando a la funcion con dos argumentos
saludar("maria", "femenino") # llamando a la funcion con dos argumentos
saludar("alex", "otro") # llamando a la funcion con dos argumentos

#creando una contraseña random 
#se define una variable  (numerico) y se agrega una variable de caracteres para recorrer la linea y
#utizar esos caracteres luego se agrega una variable en entero para recorrer los indices donde simpre va arrancar con el primer indice (0)
#se definen variables(c1,c2,c3) para utilizar la cadena de texto(caracteres) y recorrerla 
def generar_contaseña(num):
    caracteres = "kjqwfkjqwfqwf"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 3
  
    contraseña = f"{caracteres[c1]}{caracteres[c2]}{caracteres[c3]}{num*2}"
    print(contraseña)
    
generar_contaseña(55)

#Creando una funcion que nos retorne valores
def generar_contaseña(num):
    caracteres = "kjqwfkjqwfqwf"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 3
  
    contraseña = f"{caracteres[c1]}{caracteres[c2]}{caracteres[c3]}{num*2}"
    print(contraseña)
    return contraseña
    
pasword = generar_contaseña(55)
frase = f"tu contraseña nueva es {pasword}"

#se muestra la contraseña retornada (pasword) y (el primer valor) de la variable num anteriormente definida
#desempaquetando la funcion 
pasword,primer_numero = generar_contaseña (55)

#mostrando los resultados obtenidos y los datos utilizados para obtenerlo 
print(f"Tu contraseña nueva es: {pasword}")
print(f"El numero utilizado para crearla fue : {primer_numero}")
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
