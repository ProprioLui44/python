class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
s1 = Student("Tommaso", 8)
s2 = Student("Giulia", 9, age=20)
print(s1.grade)
print(s1.age)