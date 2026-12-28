class bank:
    def __init__(self, name, balance,):
        self.name=name
        self.balance=balance
    def deposite(self, amount):
        if amount<=0:
            raise ValueError("Invalid amount")
        self.balance+=amount
        print("a d")
    
    def withdraw(self, amount):
        if amount<=0:
            raise ValueError("Invalid amount")
        self.balance-=amount
        print("with")
    
    def display(self):
        print("\n bank details")
        print("name:",self.name)
        print("balance:",self.balance)
try:
    b = bank("rahul", 5000000)
    b.deposite(20000)
    b.withdraw(80000)
    b.display()
except ValueError as e:
    print("Error:", e)
    