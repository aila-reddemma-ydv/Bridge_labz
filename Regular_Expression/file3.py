import re

text = "Python Java SQL"

print(re.findall(r"\w+", text))