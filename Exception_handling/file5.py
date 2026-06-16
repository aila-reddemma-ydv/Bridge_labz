try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Result =", result)