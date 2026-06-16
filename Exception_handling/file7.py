import json

try:
    with open("student.json", "r") as file:
        data = json.load(file)

    print(data)

except FileNotFoundError:
    print("JSON File Not Found")

except json.JSONDecodeError:
    print("Invalid JSON Format")