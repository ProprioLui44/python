import types


class Student:
    def __init__(self,name,promoted):
        self.name=name
        self.promoted=promoted

s1 = ("lorenzo", True)
s2 = ("mario", True)
s3 = ("stefano", False)
students = [s1, s2, s3]
passed = []
for s in students:
    if s[1] == True:
        passed.append(s[0])
print("i promossi sono:")
print(passed)
print("tutti gli studenti")
print (students)