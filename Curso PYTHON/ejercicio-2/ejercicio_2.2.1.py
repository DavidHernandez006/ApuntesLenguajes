<<<<<<< HEAD

#MUESTRA [2,3,5,7,11,13,17,19]
primos_hasta = lambda num: list(filter(lambda x: all(x % i != 0 for i in range(2, int(x ** 0.5)+1)),range(2,num)))

=======

#MUESTRA [2,3,5,7,11,13,17,19]
primos_hasta = lambda num: list(filter(lambda x: all(x % i != 0 for i in range(2, int(x ** 0.5)+1)),range(2,num)))

>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print (primos_hasta(22))