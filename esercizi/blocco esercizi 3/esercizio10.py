class Vehicle:
    def __init__(self,name):
        self.name = name

class Car(Vehicle):
    def __init__(self, name, wheels = 4):
        self.name = name
        self.wheels = wheels

c1= Car("fiat")
print(isinstance(c1, Vehicle))