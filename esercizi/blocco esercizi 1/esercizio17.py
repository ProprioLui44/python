n = int(input("Insert a number: "))
positive = 0
if n > 0:    
    positive = positive + 1
while n != 0:
    n= int(input("Insert a number: "))
    if n > 0:
        positive = positive + 1
print("The number of positive numbers is: ", positive)