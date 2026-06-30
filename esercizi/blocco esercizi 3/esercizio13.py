class Persona:
    def __init__(self, name, st, ma, en, ag, lu):
        self.name = name
        self.st = st
        self.ma = ma
        self.en = en
        self.ag = ag
        self.lu = lu

setattr(Persona, "evolution", "True")
print(list(Persona.__dict__))