import csv
print("---Exportanto Datos a csv")

equipos = [
    {"serie" : "2001", "marca": "Dell","estado":"operativo"},
    {"serie" : "2001", "marca": "Dell","estado":"operativo"}
]
with open("exporte_inventario.csv", mode ="w", newline= "") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow ({"numero de serie","marca","estado actual"})
    for equipo in equipos:
        escritor.writerow[{equipo["serie"],equipo["marca"],equipo["estado"]}]
print("archivo generado con exito")       