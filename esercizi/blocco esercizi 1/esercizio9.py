grade = int(input("Enter the grade: "))
if grade < 0:
    print("invalid grade")
elif grade < 60:
    print("Fail")
elif grade >=60 and grade <= 79:
    print("Pass")
elif grade >=80 and grade <=100:
    print("Excellent")
else:
    print("invalid grade")