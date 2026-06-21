<<<<<<< HEAD
import re

text = "Este es un ejemplo de una página web: https://proyectodalto.com y también podemos visitar http://example.org"

pattern = "https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

result = re.findall(pattern, text)

=======
import re

text = "Este es un ejemplo de una página web: https://proyectodalto.com y también podemos visitar http://example.org"

pattern = "https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

result = re.findall(pattern, text)

>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
print(result)