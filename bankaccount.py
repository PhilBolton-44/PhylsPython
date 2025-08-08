class BankAccount:
    def __init__(self, account_number,balance):
        self.account_number = account_number
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f'Deposited {amount} The Current Balance is {self.balance}')
        else:
            print('Deposited 0 ')
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f'Amount Withdrawn {amount}' )
        else:
            print('Insufficient Balance')
    def get_balance(self):
        return self.balance

account = BankAccount(1780,100)
account.deposit(100)
account.withdraw(300)
print(account.get_balance())