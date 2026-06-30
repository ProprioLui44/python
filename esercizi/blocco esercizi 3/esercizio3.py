class Student:
    def __init__(self, name="", grade=0):
        self.name = name
        self.grade = grade
s1 = Student("Tommaso", 8)
s2 = Student("Lorenzo", 9)  
print(s1.name,s1.grade) 
print(s2.name,s2.grade)
