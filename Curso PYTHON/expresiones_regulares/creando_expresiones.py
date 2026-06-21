<<<<<<< HEAD
import re

#detectando un numero CABA y ocultandolo
texto = "Hola Pedro, mi numero es: +54 11 4321-4321 +54 11 4421-4523"

pattern = r'\+\d{2}\s\d{2}\s\d{4}-\d{4}'

remplazo = re.sub(pattern,"(Número oculto)",texto)

=======
import re

#detectando un numero CABA y ocultandolo
texto = "Hola Pedro, mi numero es: +54 11 4321-4321 +54 11 4421-4523"

pattern = r'\+\d{2}\s\d{2}\s\d{4}-\d{4}'

remplazo = re.sub(pattern,"(Número oculto)",texto)

>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(remplazo)