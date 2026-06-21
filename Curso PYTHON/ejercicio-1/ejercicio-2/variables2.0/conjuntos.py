<<<<<<< HEAD
#creando un conjunto con set ()
conjunto = set([1, 2, 3, 4, 5,"david", True, 3.14 ])
print(conjunto)    

#creando un conjunto dentro de otro conjunto

conjunto2 = frozenset([2, "dato3"])
conjunto3 = {conjunto2,"dato4"}
print(conjunto3)

#teoria de conjuntos: union, interseccion, diferencia y diferencia simetrica
conjuntoA = {1, 2, 3, 4, 5}
conjuntoB = {4, 5, 6, 7, 8}

#verificando relaciones entre conjuntos
resultado = conjuntoA.issubset(conjuntoB) #verificar si conjuntoA es un subconjunto de conjuntoB
print(resultado) #False
resultado = conjuntoA.issuperset(conjuntoB) #verificar si conjuntoA es un superconjunto de conjuntoB
print(resultado) #False
resultado = conjuntoA.isdisjoint(conjuntoB) #verificar si conjuntoA y conjuntoB no tienen elementos en común
#verificando si un elemento pertenece a un conjunto
print(3 in conjuntoA) #True
print(6 in conjuntoA) #False

#union
union = conjuntoA | conjuntoB
print("Unión:", union)

#intersección
interseccion = conjuntoA & conjuntoB
print("Intersección:", interseccion)

#diferencia 
diferencia = conjuntoA - conjuntoB
print("Diferencia:", diferencia)

#diferencia simétrica
diferencia_simetrica = conjuntoA ^ conjuntoB
print("Diferencia simétrica:", diferencia_simetrica)



=======
#creando un conjunto con set ()
conjunto = set([1, 2, 3, 4, 5,"david", True, 3.14 ])
print(conjunto)    

#creando un conjunto dentro de otro conjunto

conjunto2 = frozenset([2, "dato3"])
conjunto3 = {conjunto2,"dato4"}
print(conjunto3)

#teoria de conjuntos: union, interseccion, diferencia y diferencia simetrica
conjuntoA = {1, 2, 3, 4, 5}
conjuntoB = {4, 5, 6, 7, 8}

#verificando relaciones entre conjuntos
resultado = conjuntoA.issubset(conjuntoB) #verificar si conjuntoA es un subconjunto de conjuntoB
print(resultado) #False
resultado = conjuntoA.issuperset(conjuntoB) #verificar si conjuntoA es un superconjunto de conjuntoB
print(resultado) #False
resultado = conjuntoA.isdisjoint(conjuntoB) #verificar si conjuntoA y conjuntoB no tienen elementos en común
#verificando si un elemento pertenece a un conjunto
print(3 in conjuntoA) #True
print(6 in conjuntoA) #False

#union
union = conjuntoA | conjuntoB
print("Unión:", union)

#intersección
interseccion = conjuntoA & conjuntoB
print("Intersección:", interseccion)

#diferencia 
diferencia = conjuntoA - conjuntoB
print("Diferencia:", diferencia)

#diferencia simétrica
diferencia_simetrica = conjuntoA ^ conjuntoB
print("Diferencia simétrica:", diferencia_simetrica)



>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
