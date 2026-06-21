<<<<<<< HEAD
#Ahorcado
# Crear el juego del ahorcado
#pistas
print("pistas".upper())
pista_1 = "Se consume"
pista_2 = "Tiene 5 letras"
pista_3 = "Es blanco"
print(pista_1)
print(pista_2)
print(pista_3)

def ahorcado():
    palabra = "Suero".lower()
    intentos = 0
    while True:
        letra = input("ingresa una letra: ")
        intentos += 1
        if letra in palabra:
            print("letra correcta")
        else:
            print("letra incorrecta")

        if intentos == 6:
            print("perdiste")
            print("la palabra era", palabra)
            break

ahorcado()

=======
#Ahorcado
# Crear el juego del ahorcado
#pistas
print("pistas".upper())
pista_1 = "Se consume"
pista_2 = "Tiene 5 letras"
pista_3 = "Es blanco"
print(pista_1)
print(pista_2)
print(pista_3)

def ahorcado():
    palabra = "Suero".lower()
    intentos = 0
    while True:
        letra = input("ingresa una letra: ")
        intentos += 1
        if letra in palabra:
            print("letra correcta")
        else:
            print("letra incorrecta")

        if intentos == 6:
            print("perdiste")
            print("la palabra era", palabra)
            break

ahorcado()

>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
