class Steering:
    def steering(self):
        print("steering start")
        
class CarSteering(Steering):
    def engage_steering(self):
        print("car steering start")

class BikeSteering(Steering):
    def engage_steering(self):
        print("bike steering start")
class Vehicle:
    def __init__(self, model, steering):
        self.model = model
        self.steering = steering
        
    def engage_steering(self):
          self.steering.steering()

v1 = Vehicle("ktm", BikeSteering())
v2 = Vehicle("panda", CarSteering())

v1.engage_steering()
v2.engage_steering()
