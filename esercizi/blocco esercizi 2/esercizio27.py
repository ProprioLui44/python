class Object:
    def __init__(self, name):
        self.name=name
    
    def describe(self,description):
        print(f"{description}")

o1 = Object("tavolino bello")
o1.describe(description="Proprio bello sto tavolino")
