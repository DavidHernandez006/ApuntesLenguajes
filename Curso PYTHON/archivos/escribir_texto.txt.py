<<<<<<< HEAD
#wrtite para escribrir en el textoo

with open ("archivos\\gfdg.txt","w", encoding="UTF-8") as archivo:
    archivo.write("P de colombia")


with open ("archivos\\gfdg.txt","w", encoding="UTF-8") as archivo:
    archivo.writelines(["P de colombia\n","M de millos"])
    

with open ("archivos\\gfdg.txt","w", encoding="UTF-8") as archivoo:
    for i in range (5):
=======
#wrtite para escribrir en el textoo

with open ("archivos\\gfdg.txt","w", encoding="UTF-8") as archivo:
    archivo.write("P de colombia")


with open ("archivos\\gfdg.txt","w", encoding="UTF-8") as archivo:
    archivo.writelines(["P de colombia\n","M de millos"])
    

with open ("archivos\\gfdg.txt","w", encoding="UTF-8") as archivoo:
    for i in range (5):
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
        archivoo.write(f"linea {i+1} agregada \n")