import re

mobile = input("enter mobile:")

if re.match(r"^[0-9]{10}$", mobile):
    print("Valid")
else:
    print("Invalid")