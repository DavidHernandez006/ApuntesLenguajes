<<<<<<< HEAD
#promedio de duracion
otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4
dalto_curso = 1.5

#diferencia de duracion

diferencia_con_min = (1 - dalto_curso / otros_cursos_min) * 100
diferencia_con_max = (1 - dalto_curso / otros_cursos_max) * 100
diferencia_con_promedio = (1 - dalto_curso / otros_cursos_promedio) * 100


print(f"el curso de dalto dura un {round(diferencia_con_min, 1)}% menos que el curso mas rapido")
print(f"el curso de dalto dura un {round(diferencia_con_max, 1)}% menos que el mas lento")
=======
#promedio de duracion
otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4
dalto_curso = 1.5

#diferencia de duracion

diferencia_con_min = (1 - dalto_curso / otros_cursos_min) * 100
diferencia_con_max = (1 - dalto_curso / otros_cursos_max) * 100
diferencia_con_promedio = (1 - dalto_curso / otros_cursos_promedio) * 100


print(f"el curso de dalto dura un {round(diferencia_con_min, 1)}% menos que el curso mas rapido")
print(f"el curso de dalto dura un {round(diferencia_con_max, 1)}% menos que el mas lento")
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(f"el curso de dalto dura un {round(diferencia_con_promedio, 1)}% menos que el promedio")