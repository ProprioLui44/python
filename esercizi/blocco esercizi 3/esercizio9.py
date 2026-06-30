class Persona:
    def __init__(self, nome, st, ma, en, ag, lu):
        self.nome = nome
        self.st = st
        self.ma = ma
        self.en = en
        self.ag = ag
        self.lu = lu

p1 = Persona("Arsene", 25 , 20, 25, 15, 30)
print(list(Persona.__dict__)) 
print(list(p1.__dict__))
