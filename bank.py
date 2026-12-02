class Bank:
    def __init__(self, accno, name, type, balance):
        self.accno = accno
        self.name = name
        self.type = type
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number:", self.accno)
        print("Name:", self.name)
        print("Account Type:", self.type)
        print("Balance:", self.balance)


b1 = Bank(101, "Anu", "Savings", 5000)
b1.deposit(2000)
b1.withdraw(1000)
b1.display()
