class Persona:
    def __init__(self, name, st, ma, en, ag, lu):
        self.name = name
        self.st = st
        self.ma = ma
        self.en = en
        self.ag = ag
        self.lu = lu

p1 = Persona("Arsene", 25 , 20, 25, 15, 30)

print(getattr(p1, "name", "attribute not found"))