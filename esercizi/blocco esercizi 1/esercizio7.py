username = input("Enter your username: ")
password = input("Enter your password: ")
print (username == "admin")
if password:
    print("login OK")
else:
    print("login failed - password is empty")