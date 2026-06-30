age = int(input("Enter your age: "))
if age >=0 and age < 14:
    print("child.")
elif age >=14 and age <= 17:
    print("teen.")
elif age >= 18 and age <= 104:
    print("adult.")
else:
    print("you transcend the time.")