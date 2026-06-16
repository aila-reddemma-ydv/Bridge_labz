import re 
text = "abc123xyz45"
pattern=r"/d+"
print(len("".join(re.findall(r"\d+",text))))