class Swimmer:
    def fly():
        print("I fly swimming")

class Flyer:
    def fly():
        print("I fly")

class Duck(Flyer, Swimmer):
    print("i am a duck")


Flyer.fly()
Swimmer.fly()
print(Duck.mro)