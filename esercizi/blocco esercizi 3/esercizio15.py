class Account:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
    
    def deposit(self, amount):
        self.__balance = self.__balance + amount

    def get_balance(self):
        return self.__balance

a1= Account ("Lorenzo", 67)
print(a1.name)
print(a1.balance)#AttributeError: 'Account' object has no attribute 'balance' perché balance è un attributo privato
print(a1.get_balance())#67