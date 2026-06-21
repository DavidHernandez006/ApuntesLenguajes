<<<<<<< HEAD
import csv

with open("archivos\\datos.csv") as archivo:
    reader = csv.reader(archivo)
    for row in reader:
=======
import csv

with open("archivos\\datos.csv") as archivo:
    reader = csv.reader(archivo)
    for row in reader:
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
        print(row)