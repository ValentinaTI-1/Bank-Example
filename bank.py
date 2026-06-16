

class Bank:
    
    def __init__(self, name):
        self.name = name
        self.customers = []
        
    def add_customer(self, customer):
        """Adds customer to customers list"""
        self.customers.append(customer)
    
    def find_customer(self, customer_id):
        """Finds customer from customers list"""
        if not self.customers:
            return "Customer list empty"
        
        if customer_id in self.customers:
            return f"{customer_id} exists in the bank"
        else:
            return "Customer not found"
        
    
class Customer:
    
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name
        self.accounts = []
        
    def add_account(self, account):
        """Adds account to accounts list"""
        self.accounts.append(account)
    
    def get_account(self, account):
        """Gets account"""
        if not self.accounts:
            return "Account not found"
        
        if account in self.accounts:
            return account
        else:
            return "Account not found"
            
    
class Account:
    
    def __init__(self, account_number):
        self.account_number = account_number
        self.balance = 0
        self.transactions = []
        
    def display_transactions_list(self):
        
        print("TRANSACTIONS")
        
        if not self.transactions:
            print("No transactions")
        
        for transaction in self.transactions:
            print(transaction.amount, transaction.description)
            
        print("End of transactions")

        
    def deposit(self, amount):
        """Deposits amount on account balance"""
        if amount == 0:
            return "Amount should be at least $10."
        
        if amount < 10:
            return "Amount should be at least $10"
            
        self.balance += amount
        deposit_transaction = Transaction(amount)
        self.transactions.append(deposit_transaction)
        
        return f"{amount} added successfully"
    
    def withdraw(self, amount):
        """Withdraws amount from account balance"""
        if self.balance == 0: 
            return "Nonsufficient funds"
        
        if amount > self.balance:
            return "Nonsufficient funds"
        else:
            self.balance -= amount
            withdraw_transaction = Transaction(amount)
            self.transactions.append(withdraw_transaction)
            return "Withdrawl successful"

    def transfer(self, amount, account):
        """Transfers amount to another account"""
        if amount == 0:
            return "Amount must be at least $5"
        
        elif amount > self.balance:
            return "Nonsufficient funds"
        
        elif amount < 5:
            return "Amount must be at least $5"
        
        else:
            self.balance -= amount
            account.balance += amount 
            transfer_transaction = Transaction(amount)
            self.transactions.append(transfer_transaction)
            return "Transfer successful"
    
    def get_balance(self):
        """Gets current balance"""
        return self.balance
    
        
class Transaction:
    
    def __init__(self, amount, description= None):
        self.amount = amount
        self.description = description
        
    # def display(self):
        


