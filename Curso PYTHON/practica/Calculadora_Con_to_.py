<<<<<<< HEAD
#Calculadora con funciones
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b
def main():
    while True:
        print("Calculadora simple con funciones")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        opcion = int(input("Selecciona una opcion: "))
        if opcion == 5:
            break
        num1 = float(input("ingresa un numero: "))
        num2 = float(input("ingresa otro numero: "))
        if opcion == 1:
            print("La suma es: ", sumar(num1, num2))
        elif opcion == 2:
            print("La resta es: ", restar(num1, num2))
        elif opcion == 3:
            print("La multiplicacion es: ", multiplicar(num1, num2))
        elif opcion == 4:
            print("La division es: ", dividir(num1, num2))
if __name__ == "__main__":
    main()
=======
#Calculadora con funciones
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b
def main():
    while True:
        print("Calculadora simple con funciones")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        opcion = int(input("Selecciona una opcion: "))
        if opcion == 5:
            break
        num1 = float(input("ingresa un numero: "))
        num2 = float(input("ingresa otro numero: "))
        if opcion == 1:
            print("La suma es: ", sumar(num1, num2))
        elif opcion == 2:
            print("La resta es: ", restar(num1, num2))
        elif opcion == 3:
            print("La multiplicacion es: ", multiplicar(num1, num2))
        elif opcion == 4:
            print("La division es: ", dividir(num1, num2))
if __name__ == "__main__":
    main()
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
    