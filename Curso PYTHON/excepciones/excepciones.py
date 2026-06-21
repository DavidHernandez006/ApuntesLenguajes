<<<<<<< HEAD
#creando funcion que suma numeros
def sumar_dos():

    while True:
        #pidiendo numeros
        a = input("ingresa un numero: ")
        b = input("ingresa otro numero: ")
        #Intenando convertir a int y sumarlos
        try:
            resultado = int(a) + int(b)
        #en caso de error, se ejecuta este bloque
        except ValueError as e:
            print("error, ingresa numeros validos")
            print(f"error: {e}")
        #si no hay error, se ejecuta este bloque
        else:
            break
        #se ejecuta siempre
        finally:
            print("fin del programa")

    #mostrando resultado
    return resultado
=======
#creando funcion que suma numeros
def sumar_dos():

    while True:
        #pidiendo numeros
        a = input("ingresa un numero: ")
        b = input("ingresa otro numero: ")
        #Intenando convertir a int y sumarlos
        try:
            resultado = int(a) + int(b)
        #en caso de error, se ejecuta este bloque
        except ValueError as e:
            print("error, ingresa numeros validos")
            print(f"error: {e}")
        #si no hay error, se ejecuta este bloque
        else:
            break
        #se ejecuta siempre
        finally:
            print("fin del programa")

    #mostrando resultado
    return resultado
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(sumar_dos())