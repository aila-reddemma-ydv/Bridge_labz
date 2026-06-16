student = {
    "name": "Reema",
    "marks": 90
}

try:
    key = input("Enter key: ")
    print(student[key])

except KeyError:
    print("Key Not Found")