<<<<<<< HEAD
# 2 listas con nombres y apellidos
nombres = ["David","Jose","Juan","Camila","Roberto","Lucas"]
apellidos = ["Hernandez","Carrascal","Ramirez","Perez","Bernal","Falcao"]

#Registrar esta informacion en un TXT de forma optima
# Se crea el archivo luego se escribre la cadena de texto con (writelines) y se hace una lista para que quede
#en una sola linea utilizando el for y el zip para traer todos los datos
with open ("archivos_problemas_resueltos.py\\nombres_y_apellidos.txt","w") as arch:
    arch.writelines ("Los datos son:\n\n")
=======
# 2 listas con nombres y apellidos
nombres = ["David","Jose","Juan","Camila","Roberto","Lucas"]
apellidos = ["Hernandez","Carrascal","Ramirez","Perez","Bernal","Falcao"]

#Registrar esta informacion en un TXT de forma optima
# Se crea el archivo luego se escribre la cadena de texto con (writelines) y se hace una lista para que quede
#en una sola linea utilizando el for y el zip para traer todos los datos
with open ("archivos_problemas_resueltos.py\\nombres_y_apellidos.txt","w") as arch:
    arch.writelines ("Los datos son:\n\n")
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
    [arch.writelines (f"Nombre: {n}\nApellido: {a}\n----------\n") for n,a in zip(nombres,apellidos)]