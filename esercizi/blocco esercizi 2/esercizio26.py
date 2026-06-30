class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def travel(self, starting, destination):
        print(f"{self.name} goes from {starting} to {destination}")

p1 = Person("Peter Parker", 23)
p1.travel(starting="House",destination="Avengers Tower")
p2 = Person("Bruce Wayne", 30)
p2.travel(starting="Wayne Mansion",destination="Batcave")