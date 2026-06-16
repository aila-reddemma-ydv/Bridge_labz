import re

text = "My age is 22"

print(re.sub(r"\d+", "*", text))