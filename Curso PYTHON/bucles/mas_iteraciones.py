<<<<<<< HEAD

frutas  = ["manzana", "banana", "naranja", "pera", "uva"]
Nombre_Cadena_De_Texto = "David Hernández"
Numeros = [1, 2, 3, 4, 5]

# Imprime cada fruta en la lista, excepto "banana"
for fruta in frutas:
    if fruta == "banana":
        continue
    print(f"Me gusta la {fruta}")

# Imprime cada fruta en la lista, pero detiene el bucle cuando encuentra "pera" (el else no se ejecuta porque el bucle se detiene con break)
for fruta in frutas:
    if fruta == "pera":
        break
else:
    print("No se encontró la pera en la lista")
    
    print(f"Me gusta la {fruta}")
    
#recoriendo una cadena de texto con un bucle for 
for letra in Nombre_Cadena_De_Texto:
    print(f"la letra es: {letra}")
    
#for en una sola linea para crear una nueva lista con los numeros multiplicados por 2
numeros_multiplicados = [numero * 4 for numero in Numeros] 
=======

frutas  = ["manzana", "banana", "naranja", "pera", "uva"]
Nombre_Cadena_De_Texto = "David Hernández"
Numeros = [1, 2, 3, 4, 5]

# Imprime cada fruta en la lista, excepto "banana"
for fruta in frutas:
    if fruta == "banana":
        continue
    print(f"Me gusta la {fruta}")

# Imprime cada fruta en la lista, pero detiene el bucle cuando encuentra "pera" (el else no se ejecuta porque el bucle se detiene con break)
for fruta in frutas:
    if fruta == "pera":
        break
else:
    print("No se encontró la pera en la lista")
    
    print(f"Me gusta la {fruta}")
    
#recoriendo una cadena de texto con un bucle for 
for letra in Nombre_Cadena_De_Texto:
    print(f"la letra es: {letra}")
    
#for en una sola linea para crear una nueva lista con los numeros multiplicados por 2
numeros_multiplicados = [numero * 4 for numero in Numeros] 
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(numeros_multiplicados)