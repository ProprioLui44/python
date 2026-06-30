class Student:
    def __init__(self, name="", grade=0):
        self.name = name
        self.grade = grade
    
    def __str__(self):
        a = f"student: {self.name} (grade: {self.grade})"
        return a
    
print(getattr(Student, "__str__", "attribute not found"))