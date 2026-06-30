class Vehicle:
    def __init__(self, year, model):
        self.year = year
        self.model = model

    def describe(self):
        print(f"description: year {self.year}, model {self.model}")

        class subclass:
            def super__init__(self, year, model, color):
                super().__init__(year, model)
                self.color = color

class Car(Vehicle):
    def __init__(self, year, model, doors = 4):
        super().__init__(year, model)
        self.doors = doors

    def describe(self):
        print(f"description: year {self.year}, model {self.model}, doors {self.doors}")

class ElectricCar(Car):
    def __init__(self, year, model, doors=4, electrical = True):
        super().__init__(year, model, doors,)
        self.electrical = electrical

    def describe(self):
        if(self.electrical == True):
            print(f"description: year {self.year}, model {self.model}, doors {self.doors} and it's electrical")
        else:
            print(f"description: year {self.year}, model {self.model}, doors {self.doors} and it's not electrical")

v1 = Vehicle( 2022, "fiat")
v1.describe()
c1 = Car(2025, "Nissan", 4)
c1.describe()
e1 = ElectricCar(2026, "Citroen", 5, False)
e1.describe()
