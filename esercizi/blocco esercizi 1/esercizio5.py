age = int(input("Enter your age: "))
if age >= 18:
    has_id = True
else:
    has_id = False
if has_id == True:
    print("Access granted.")
else:
    print("Access denied.")