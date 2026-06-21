<<<<<<< HEAD
numeros = [1,2,3,3,6,7,3,0]
#crea una funcion anonima, retorna automatica
mupltiplar_por_dos = lambda x : x*2

#creando funcion comun que diga si es par o no
def es_par(num):
    if (num%2==0):  #todo numero que sea par al dividirlo no deja residuos / restos
        return True 

#usando filter con una funcion comun 
numeros_pares = filter (es_par,numeros)

print (list(numeros_pares)) #se le da la funcion (list) para que pueda ejecutarlo como una lista

#creando lo mismo que antes pero con lamba 
numeros_pares = filter(lambda numero : numero%2 == 0,numeros)
=======
numeros = [1,2,3,3,6,7,3,0]
#crea una funcion anonima, retorna automatica
mupltiplar_por_dos = lambda x : x*2

#creando funcion comun que diga si es par o no
def es_par(num):
    if (num%2==0):  #todo numero que sea par al dividirlo no deja residuos / restos
        return True 

#usando filter con una funcion comun 
numeros_pares = filter (es_par,numeros)

print (list(numeros_pares)) #se le da la funcion (list) para que pueda ejecutarlo como una lista

#creando lo mismo que antes pero con lamba 
numeros_pares = filter(lambda numero : numero%2 == 0,numeros)
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print (list(numeros_pares))