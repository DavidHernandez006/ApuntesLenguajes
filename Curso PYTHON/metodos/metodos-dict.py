<<<<<<< HEAD
# diccionario={
#     "nombre": "David",
#     "apellido": "Hernandez",
#     "edad": 29
# }

# claves = diccionario.keys() #devuelve las claves del diccionario
# print(claves) #imprime las claves del diccionario

# #devuelve los valores del diccionario sin que el programa se caiga si la clave no existe
# clave = diccionario.get ("nombre") #devuelve el valor de la clave "nombre"

# diccionario.pop("edad") #elimina la clave "edad" y su valor del diccionario
# print(diccionario) #imprime el diccionario sin la clave "edad"


# diccionario_iterable = diccionario.items() #devuelve un objeto iterable con las claves y valores del diccionario
# print(diccionario_iterable) #imprime el objeto iterable con las claves y valores del diccionario

# #eliminando todo del diccionario
# diccionario.clear() #elimina todo el contenido del diccionario
# print(diccionario) #imprime un diccionario vacio {}


# actualizar el valor de una clave en el diccionario
employee_dict = {"name": "Alice", "age": 30, "department": "HR"}


def update_employee_info(employee_dict, key, value):
    # Update the dictionary with the new key and value
    employee_dict[key] = value

    # Return the updated dictionary
    return employee_dict

print(
    update_employee_info(employee_dict, "name", "bob")
)  # Output: {'name': 'Alice', 'age': 31, 'department': 'HR'}

frutas = ["manzana", "pera", "naranja"]

def agregar_fruta(frutas):
    frutas.append("mandarina")

    return frutas

print(agregar_fruta(frutas))

diccionario_frutas = {
    "manzana": 1,
    "pera": 2,
    "naranja": 3
}


def agregar_fruta_diccionario(diccionario_frutas, fruta):
    diccionario_frutas.update({fruta: 1})

    return diccionario_frutas

print(agregar_fruta_diccionario(diccionario_frutas, "mandarina"))


concesionario = [
    {
        "marca": "Toyota",
        "modelo": "Corolla",
        "precio": 10000
    },
    {
        "marca": "Honda",
        "modelo": "Civic",
        "precio": 12000
    },
    {
        "marca": "Ford",
        "modelo": "Focus",
        "precio": 8000
    }
]

def busqueda_de_coches(marca, modelo):
    for coche in concesionario:
        if coche["marca"] == marca and coche["modelo"] == modelo:
            return coche
    return None

=======
# diccionario={
#     "nombre": "David",
#     "apellido": "Hernandez",
#     "edad": 29
# }

# claves = diccionario.keys() #devuelve las claves del diccionario
# print(claves) #imprime las claves del diccionario

# #devuelve los valores del diccionario sin que el programa se caiga si la clave no existe
# clave = diccionario.get ("nombre") #devuelve el valor de la clave "nombre"

# diccionario.pop("edad") #elimina la clave "edad" y su valor del diccionario
# print(diccionario) #imprime el diccionario sin la clave "edad"


# diccionario_iterable = diccionario.items() #devuelve un objeto iterable con las claves y valores del diccionario
# print(diccionario_iterable) #imprime el objeto iterable con las claves y valores del diccionario

# #eliminando todo del diccionario
# diccionario.clear() #elimina todo el contenido del diccionario
# print(diccionario) #imprime un diccionario vacio {}


# actualizar el valor de una clave en el diccionario
employee_dict = {"name": "Alice", "age": 30, "department": "HR"}


def update_employee_info(employee_dict, key, value):
    # Update the dictionary with the new key and value
    employee_dict[key] = value

    # Return the updated dictionary
    return employee_dict

print(
    update_employee_info(employee_dict, "name", "bob")
)  # Output: {'name': 'Alice', 'age': 31, 'department': 'HR'}

frutas = ["manzana", "pera", "naranja"]

def agregar_fruta(frutas):
    frutas.append("mandarina")

    return frutas

print(agregar_fruta(frutas))

diccionario_frutas = {
    "manzana": 1,
    "pera": 2,
    "naranja": 3
}


def agregar_fruta_diccionario(diccionario_frutas, fruta):
    diccionario_frutas.update({fruta: 1})

    return diccionario_frutas

print(agregar_fruta_diccionario(diccionario_frutas, "mandarina"))


concesionario = [
    {
        "marca": "Toyota",
        "modelo": "Corolla",
        "precio": 10000
    },
    {
        "marca": "Honda",
        "modelo": "Civic",
        "precio": 12000
    },
    {
        "marca": "Ford",
        "modelo": "Focus",
        "precio": 8000
    }
]

def busqueda_de_coches(marca, modelo):
    for coche in concesionario:
        if coche["marca"] == marca and coche["modelo"] == modelo:
            return coche
    return None

>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(busqueda_de_coches("Toyota", "Corolla"))