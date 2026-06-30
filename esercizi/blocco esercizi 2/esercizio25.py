class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def greet(self):
        print(f"si, sono {self.name} e ho {self.age} anni")

p1 = Person("Peter Parker", 23)
p1.greet()
p2 = Person("Bruce Wayne", 30)
p2.greet()