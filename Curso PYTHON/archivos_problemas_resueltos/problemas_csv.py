<<<<<<< HEAD
#cambiar el tipo de dato de una columna
import pandas as pd
df= pd.read_csv("archivos_problemas_resueltos\datos.csv")

#convertir a sting los datos de una columna
df ["edad"] = df["edad"].astype(str)

#mostrar el tipo de dato del primer elemento de la columna edad
print (type(df["edad"][0]))

#remplazando los datos "demencial" por "Maestro"
df ["apellido"].replace ("demencial","leyenda",inplace =True)

#Mostrando la columna apellido 
print (df["apellido"])

#eliminando filas vacias 
df= df.dropna()
print(df)

#eliminando las filas repetidas
df = df.drop_duplicates()
print (df)

#creando un CSV con el dataframe resultante (limpio)
=======
#cambiar el tipo de dato de una columna
import pandas as pd
df= pd.read_csv("archivos_problemas_resueltos\datos.csv")

#convertir a sting los datos de una columna
df ["edad"] = df["edad"].astype(str)

#mostrar el tipo de dato del primer elemento de la columna edad
print (type(df["edad"][0]))

#remplazando los datos "demencial" por "Maestro"
df ["apellido"].replace ("demencial","leyenda",inplace =True)

#Mostrando la columna apellido 
print (df["apellido"])

#eliminando filas vacias 
df= df.dropna()
print(df)

#eliminando las filas repetidas
df = df.drop_duplicates()
print (df)

#creando un CSV con el dataframe resultante (limpio)
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
df.to_csv("archivos_problemas_resueltos\\datos_limpios.csv")