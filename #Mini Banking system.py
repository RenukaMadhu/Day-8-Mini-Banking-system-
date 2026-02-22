#Mini Banking system
class BankAccount:
    
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.")
        elif amount <= 0:
            print("Invalid withdrawal amount.")
        else:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")
    
    def check_balance(self):
        print(f"Current balance: {self.balance}")


# Creating object
account1 = BankAccount("Renuka", 1000)

account1.deposit(500)
account1.withdraw(300)
account1.check_balance()