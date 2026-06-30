class Account:
    def __init__(self, name, transaction):
        self.name = name
        self.transaction = transaction
    
    def __log_transaction(self, amount):
        print(f"transaction: {amount} euros")

    def show_transaction(self):
        getattr(self, "_Account__log_transaction")(self.__transaction)

a1= Account ("Lorenzo", 67)
#print(a1.transaction)
print(a1.show_transaction())