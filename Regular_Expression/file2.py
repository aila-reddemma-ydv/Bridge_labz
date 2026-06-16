import re

text = "My marks are 90 and 95"

result = re.findall(r"\d+", text)

print(result)