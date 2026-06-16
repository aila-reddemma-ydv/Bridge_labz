username = "admin"
password = "1234"

for i in range(3):
    u = input("Username: ")
    p = input("Password: ")

    if u == username and p == password:
        print("Login Successful")
        break
else:
    raise Exception("Account Locked")
