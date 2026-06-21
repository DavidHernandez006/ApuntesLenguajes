def criba_eratostenes(limite):
    """Genera todos los números primos hasta el límite usando la Criba de Eratóstenes."""
    es_primo = [True] * (limite + 1)
    es_primo[0] = es_primo[1] = False

    p = 2
    while p * p <= limite:
        if es_primo[p]:
            for multiplo in range(p * p, limite + 1, p):
                es_primo[multiplo] = False
        p += 1

    return [num for num, primo in enumerate(es_primo) if primo]


def es_primo(n):
    """Verifica si un número específico es primo."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def primos_en_rango(inicio, fin):
    """Genera primos dentro de un rango específico."""
    return [n for n in range(inicio, fin + 1) if es_primo(n)]


# --- Ejemplos de uso ---

# 1. Primos hasta 100
limite = 100
primos = criba_eratostenes(limite)
print(f"Primos hasta {limite}:")
print(primos)
print(f"Total: {len(primos)} primos\n")

# 2. Verificar si un número es primo
numero = 97
print(f"¿Es {numero} primo? {es_primo(numero)}\n")

# 3. Primos en un rango
inicio, fin = 50, 150
primos_rango = primos_en_rango(inicio, fin)
print(f"Primos entre {inicio} y {fin}:")
print(primos_rango)
print(f"Total: {len(primos_rango)} primos")