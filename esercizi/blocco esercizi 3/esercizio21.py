class Flyer:
    def fly(self):
        print("I fly")

class Swimmer:
    def fly(self):
        print("I fly swimming")

class Duck(Flyer, Swimmer):
  def __init__(self):
    pass
  # print("i am a duck")

f1 = Flyer()
s1 = Swimmer()
d1 = Duck()

f1.fly()
s1.fly()
print(Duck.__mro__)