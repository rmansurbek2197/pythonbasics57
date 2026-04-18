class User:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(("deposit", amount))
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient balance"
        self.balance -= amount
        self.transactions.append(("withdrawal", amount))
        return self.balance

    def transaction_history(self):
        return self.transactions

class DigitalWallet:
    def __init__(self):
        self.users = {}

    def create_user(self, name, balance=0):
        self.users[name] = User(name, balance)

    def get_user(self, name):
        return self.users.get(name)

    def deposit(self, name, amount):
        user = self.users.get(name)
        if user:
            return user.deposit(amount)
        return "User not found"

    def withdraw(self, name, amount):
        user = self.users.get(name)
        if user:
            return user.withdraw(amount)
        return "User not found"

    def transaction_history(self, name):
        user = self.users.get(name)
        if user:
            return user.transaction_history()
        return "User not found"

class Transaction:
    def __init__(self, type, amount):
        self.type = type
        self.amount = amount

digital_wallet = DigitalWallet()
digital_wallet.create_user("John", 1000)
digital_wallet.create_user("Alice", 500)

print(digital_wallet.deposit("John", 500))
print(digital_wallet.withdraw("John", 200))
print(digital_wallet.deposit("Alice", 300))
print(digital_wallet.withdraw("Alice", 100))

print(digital_wallet.transaction_history("John"))
print(digital_wallet.transaction_history("Alice"))