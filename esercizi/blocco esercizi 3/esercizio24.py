class A:
    def __init__(self, action = "A"):
        self.action = action

class B:
    def __init__(self, action = "B"):
        self.action = action

    def action(self):
        print(f"{self.action}")

A.action()
B.action()