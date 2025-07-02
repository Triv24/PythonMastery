# A CLI Based Bank System is to be created using Object Oriented Programming :

class Transaction:
    def __init__(self, amount, type):
        self.amount = amount
        self.type = type


class Account:
    def __init__(self, account_number,holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0 :
            self.balance += amount
            self.transaction.append(Transaction(amount, "Deposit"))
            print(f"Deposit of {amount} Successful...\nNew Balance : {self.balance}")
        else:
            print("Invalid Deposit Amount...") 

    def withdrawal(self, amount):
        if 0 < amount < self.balance:
            self.balance -= amount
            self.transactions.append(Transaction(amount, "Withdrawal"))
            print(f"Withdrawal of {amount} Successful...\nNew Balance : {self.balance}")
        else:
            print("Invalid Withdrawal Amount...")

    def display_transaction(self):
        for transaction in self.transactions:
            print(f"{transaction.type} : Rs.{transaction.amount}")

    def  display_balance(self):
        print(f"Account Number : {self.account_number}\nBalance : {self.balance}")




class Bank:

    def __init__(self, name):
        self.name = name
        self.accounts = {}

    def create_account(self, account_number, holder_name, initial_balance=0):
        if account_number not in self.accounts:
            self.accounts[account_number] = Account(account_number, holder_name, initial_balance)
            print(f"Account {account_number} created successfully...")
        else:
            print(f"Account {account_number} already exists...")

    def get_account(self, account_number):
        return self.accounts.get(account_number)
    

# MAIN Method starts here...

bank = Bank("Azizi Bank")

# Create Account :
alice_account = bank.create_account(1001, "Alice", 1000)
bob_account = bank.create_account(1003, "Bob", 500)

# Accessing Accounts :
alice_account = bank.get_account(1001)
bob_account = bank.get_account(1003)

# Making Transaction :
alice_account.deposit(500)
alice_account.withdrawal(200)
alice_account.display_balance()
alice_account.display_transaction()


