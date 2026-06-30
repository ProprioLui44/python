class Vehicle:
    type = "car"
    type = "supercar"
    def __init__(self, model, type):
        self.model = model


v1 = Vehicle("Fiat Panda", "car")
v2 = Vehicle("Batmobile", "supercar")

print(v1.type, v2.type)
print(Vehicle.type)