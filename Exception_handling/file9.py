class InsufficientBalanceError(Exception):
    pass

balance = 5000
amount = int(input("Enter withdrawal amount: "))

try:
    if amount > balance:
        raise InsufficientBalanceError("Insufficient Balance")

    print("Withdrawal Successful")

except InsufficientBalanceError as e:
    print(e)