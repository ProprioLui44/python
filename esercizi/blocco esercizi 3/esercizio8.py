class Course:
    def __init__(self, name, subscribers=[]):
        self.name = name
        self.subscribers = subscribers

    def __add__(self, other):
        if (isinstance(other, Course)):
            bigger_course = self.course + other.course 
            return bigger_course
        else:
            print("somma non pottibbile")
            return None



c1 = subscribers = ["Tommaso", "Lorenzo", "Giulia", "Adolfo"]
c2 = subscribers = ["Vector", "Hector", "Pablo", "Azziz"]
print(c1 + c2)