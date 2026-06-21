import random
intentos = 7
numrandom = random.randint(1,100)
numCorrecto = numrandom
while True:
   
    num= int(input("Adivina el numero del 1 al 100, tienes 7 intentos: "))
    if num == numCorrecto:
        print("Felicidades numero correcto")
        break
    elif num != numCorrecto:
        intentos -= 1
        (print("Numero incorrecto te quedan: " + str(intentos)))
    if intentos == 4:
        print("""Deseas algun comodin:
            1.Es multiplo de 3?
            2.Esta entre 1 y 50? 
            3.Esta entre 51 y 100?
            4.El primer digito es mayor que el ultimo?
            5.No, continuar""")
        numComodin = int(input("Digite el numero del comodin: "))
        if numComodin == 1:
            num = num/3 == 0
            intentos +=1
            print("Tu numero si es divisible por 3, se te agrega 1 intento mas")
        elif numComodin == 2:
            if numCorrecto >= 1 and numCorrecto <= 50 :
                print("El numero esta entre 1 y 50")  
            else:
                print("El numero no se encuentra entre 1 y 50")
        elif numComodin == 3:
            if numCorrecto > 50 and numCorrecto <= 100:
                print("EL numero esta entre 51 y 100")
            else:
                 print("El numero no se encuentra entre 51 y 100")
       
        elif numComodin == 4 :
            primerNum = numCorrecto//10
            ultimoNum = numCorrecto%10
            if primerNum > ultimoNum:
                print("SI, el primer digito es mayor que el ultimo digito")
            else:
                print("No, el primer digito no es mayor que el ultimo digito")
        elif numComodin == 5 :
            continue
        else:
            print("Por favor digite un numero del (1-5)")

    elif intentos == 0:
        print("Juego acabado, te quedaste sin intentos")
        print("El numero correcto era: " + str(numCorrecto))
        break



