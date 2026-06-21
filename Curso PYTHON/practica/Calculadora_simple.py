# ============================================================
# CALCULADORA SIMPLE — Tablas de multiplicar
# ============================================================
# Este programa imprime las tablas de multiplicar del 1 al 10
# usando dos bucles "for" anidados (uno dentro del otro).
# ============================================================

# BUCLE EXTERNO: "i" va tomando los valores 1, 2, 3 ... hasta 10
# range(1, 11) genera los números del 1 al 10
# (el 11 NO se incluye, el rango es: inicio <= x < fin)
for i in range(1, 11):

    # Imprimimos un encabezado antes de cada tabla.
    # El "\n" al inicio agrega una línea en blanco para separar visualmente.
    # La "f" delante de las comillas activa los f-strings:
    # todo lo que esté dentro de {} se reemplaza por el valor de la variable.
    print(f"\nTabla de multiplicar del {i}")

    # BUCLE INTERNO: "j" va del 1 al 10 para cada valor de "i"
    # Por cada número de la tabla exterior, recorremos los 10 multiplicadores.
    for j in range(1, 11):

        # Imprimimos la operación y el resultado en el formato:  i x j = resultado
        # {i} → valor del bucle externo  (ej: 3)
        # {j} → valor del bucle interno  (ej: 7)
        # {i*j} → producto de ambos      (ej: 21)
        print(f"{i} x {j} = {i*j}")