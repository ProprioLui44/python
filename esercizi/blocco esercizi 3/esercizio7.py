class Course:
    def __init__(self, name, subscribers=[]):
        self.name = name
        self.subscribers = subscribers

    def __len__(self):
        return len(self.subscribers)


c1 = subscribers = ["Tommaso", "Lorenzo", "Giulia", "Adolfo"]

print(len(c1))