try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Thank You")