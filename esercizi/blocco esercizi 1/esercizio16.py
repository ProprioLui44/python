password = "python"
passkey = input("Insert password: ")
if passkey == password:
    print("Access granted")
else:
    while passkey != password:
        print("Wrong password, try again")
        passkey = input("Insert password: ")
        if passkey == password:
            print("Access granted")
            break