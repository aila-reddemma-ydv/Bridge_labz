try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    print(a / b)

except (ValueError, ZeroDivisionError):
    print("Exception Occurred")