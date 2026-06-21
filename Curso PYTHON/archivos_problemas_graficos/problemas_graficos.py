<<<<<<< HEAD

import os
import pandas as pd
im port matplotlib.pyplot as plt
import seaborn as sns

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.lineplot(x="fecha", y="cantidad", data=df)

#creando un punto en el grafico en la fecha 01-05 y cantidad 5
plt.plot ("01-05",5,"o")
plt.show()



# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.lineplot(x="fecha", y="cantidad", data=df)

sns.scatterplot(x="fecha", y="cantidad", data=df)
plt.show()




# grafico de barras

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.barplot(x="fecha", y="cantidad", data=df)
plt.show()


#grafico de bigotes 

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.boxplot(x="fecha", y="cantidad", data=df)
plt.show()


#grafico circular

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

df.plot.pie(y="cantidad", autopct="%1.1f%%")
plt.show()



=======

import os
import pandas as pd
im port matplotlib.pyplot as plt
import seaborn as sns

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.lineplot(x="fecha", y="cantidad", data=df)

#creando un punto en el grafico en la fecha 01-05 y cantidad 5
plt.plot ("01-05",5,"o")
plt.show()



# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.lineplot(x="fecha", y="cantidad", data=df)

sns.scatterplot(x="fecha", y="cantidad", data=df)
plt.show()




# grafico de barras

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.barplot(x="fecha", y="cantidad", data=df)
plt.show()


#grafico de bigotes 

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

sns.boxplot(x="fecha", y="cantidad", data=df)
plt.show()


#grafico circular

# Ruta absoluta basada en la ubicación del script
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "tiempo_de_uso.csv")

df = pd.read_csv(csv_path)
print(df)

df.plot.pie(y="cantidad", autopct="%1.1f%%")
plt.show()



>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
