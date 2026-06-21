<<<<<<< HEAD
import re

email = "lucasdaltonuevogmail@gmail.c"

pattern = "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

result = re.match(pattern, email)

if result:
    print("Dirección de correo válida")
else:
=======
import re

email = "lucasdaltonuevogmail@gmail.c"

pattern = "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

result = re.match(pattern, email)

if result:
    print("Dirección de correo válida")
else:
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
    print("Dirección de correo inválida")