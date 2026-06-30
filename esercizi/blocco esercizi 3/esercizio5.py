class Student:
    def __init__(self, name="", grade=0):
        self.name = name
        self.grade = grade
    
    def __str__(self):
        a = f"student: {self.name} (grade: {self.grade})"
        return a

s1 = Student("Alice", 28)
print(str(s1))