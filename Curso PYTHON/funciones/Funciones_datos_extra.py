<<<<<<< HEAD
#creando la funcion con un parametro opcional y un valor por defecto 

def frase(nombre,apelido,adjetivo = "capo"): # valor por defecto = capo 
    return f"hola {nombre}{apelido}, eres un {adjetivo}"

frase_resultado = frase ("David","Hernandez","champion") #valor opcional = champion
=======
#creando la funcion con un parametro opcional y un valor por defecto 

def frase(nombre,apelido,adjetivo = "capo"): # valor por defecto = capo 
    return f"hola {nombre}{apelido}, eres un {adjetivo}"

frase_resultado = frase ("David","Hernandez","champion") #valor opcional = champion
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(frase_resultado)