user = input("Insert an username: ")
logged = input("Insert a 1 or 0: ")
if logged == "1":
    logged_in = True
else:
    logged_in = False
    
if logged_in == True:
    print("active")
else:
    print("inactive")