<<<<<<< HEAD
import re

text = "The quick brown fox jumps over the lazy dog"

x = re.search("^The.*dog$", text)

if x:
  print("SI")
else:
=======
import re

text = "The quick brown fox jumps over the lazy dog"

x = re.search("^The.*dog$", text)

if x:
  print("SI")
else:
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
  print("NO")