a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
if a > b:
    print(f"{a}(a) is greater than {b}(b)")
elif a < b:
    print(f"{b}(b) is greater than {a}(a)")
else:
    print(f"{a}(a) and {b}(b) are equal")