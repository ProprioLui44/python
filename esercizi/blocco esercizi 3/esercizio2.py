class Vehicle:
    type = "car"
    type = "supercar"
    def __init__(self, model, type):
        self.model = model


v1 = Vehicle("Fiat Panda", "car")
v1 = Vehicle("Fiat Panda", "poor-mobile")
v2 = Vehicle("Batmobile", "supercar")

print(Vehicle.type)
print(list(v1.__dict__))
print(list(v2.__dict__))