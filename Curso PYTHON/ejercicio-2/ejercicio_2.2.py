<<<<<<< HEAD
 #CREANDO UNA FUNCION QUE NOS DEVUELVA LOS NUMEROS PRIMOS
 #ENTRE 0 Y EL ARGUMENTO QUE PASEMOS
 
def es_primo (num):
    for i in range(2,num -1):
        if num%i == 0: return False
    return True
def primos_hasta (num):
    primos = []
    for i in range(3,num+1):
        resultado = es_primo (i)
        if resultado == True: primos.append(i)
    return primos   

resultado = primos_hasta(135)

=======
 #CREANDO UNA FUNCION QUE NOS DEVUELVA LOS NUMEROS PRIMOS
 #ENTRE 0 Y EL ARGUMENTO QUE PASEMOS
 
def es_primo (num):
    for i in range(2,num -1):
        if num%i == 0: return False
    return True
def primos_hasta (num):
    primos = []
    for i in range(3,num+1):
        resultado = es_primo (i)
        if resultado == True: primos.append(i)
    return primos   

resultado = primos_hasta(135)

>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
