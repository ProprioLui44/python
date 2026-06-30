class Car:
    def __init__(self, name):
        self.name = name
    
    def steer(self):
        print("l'auto ha il volante")

class Motorcycle:
    def __init__(self, name):
        self.name = name
        
    def steer(self):
        print(" la moto ha il non ricordo come si chiama")

list = []
c1= Car("fiat")
m1= Motorcycle("Honda")
list.append(c1)
list.append(m1)
for el in list:
    print(el.steer())