import csv

print("---IMPORTANDO DATOS DESDE CSV---")
inventario_cargado = []
try:
    with open ("c:\\Users\\Cesde\\Documents\\David\\ApuntesLenguajes\\Curso PYTHON\\archivos\\reporte_inventario.csv",mode ="r") as archivo:
        lector = csv.reader (archivo)
        for fila in lector: 
            print(f"cargando equipo:{fila[1]}(serie:{fila[0]})")
            inventario_cargado.append(fila)
    print(f"se importan {len(inventario_cargado)} equipos a python")
except FileNotFoundError:
    
    print("error: no se encuentra el archivo")