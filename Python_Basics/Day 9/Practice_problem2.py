# Create an account class with 2 attributes - balance & account no.
# create methods for debit, credit and display balance.

class Account:

    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def debit(self, amount):
        if(amount <= self.balance):
            self.balance -= amount
            print("Debited:", amount, "New balance:", self.balance)
        else:
            print("Insufficient balance:")

    def credit(self, amount):
        self.balance += amount
        print("Credited:", amount, "New balance:", self.balance)


    def display_balance(self):
        print("Account No:", self.account_no, "Balance:", self.balance) 


account1 = Account("123456789", 1000)
account1.debit(500)
print(account1.display_balance())
account1.credit(200)
print(account1.display_balance())   

