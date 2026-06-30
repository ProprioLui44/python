class Student:
    def __init__(self, name="", grade=0):
        self.name = name
        self.grade = grade

    def __eq__(self, other):
        if isinstance(other, Student):
            if (self.name == other.name and self.grade == other.grade):
                return True
            else:
                return False
        else:
            return False
        
s1 = Student("Tommaso", 8)
s2 = Student("Lorenzo", 9)  
print(s1==s2)