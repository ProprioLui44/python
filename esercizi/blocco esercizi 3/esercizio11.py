class Persona:
    def __init__(self, name, st, ma, en, ag, lu):
        self.nome = name
        self.st = st
        self.ma = ma
        self.en = en
        self.ag = ag
        self.lu = lu

print("Has a name?", hasattr(Persona, "name"))