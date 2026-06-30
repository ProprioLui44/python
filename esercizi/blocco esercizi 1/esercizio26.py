username = input("Insert username: ")
if username:
    print("valid username")
else:
    print("invalid username")
password = input("insert password: ")
if len(password) < 6:
    print("invalid password")
else:
    print("valid password")