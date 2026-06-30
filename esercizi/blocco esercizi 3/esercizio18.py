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