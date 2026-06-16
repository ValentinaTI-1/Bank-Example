from bank import Bank, Customer, Account

def show_menu():
    print("\n" + "=" * 40)
    print("         WELCOME TO PYTHON BANK")
    print("=" * 40)
    print("1. Create Customer")
    print("2. Find Customer")
    print("3. Create Account")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Transfer Money")
    print("7. Check Balance")
    print("8. View Transactions")
    print("9. Exit")
    print("=" * 40)
    
def create_customer_screen():
    print("\nCREATE CUSTOMER")
    customer_id = input("Enter Customer ID: ")
    customer_name = input("Enter Customer Name: ")

    new_customer = Customer(customer_id, customer_name)
    
    print("\nCustomer Created sucessfully.")
    input("Press ENTER to continue...")
    
    return new_customer
    
def find_customer_screen():
    print("\nFIND CUSTOMER")
    customer_id = input("Enter Customer ID: ")
    return customer_id

def create_account_screen():
    print("\nCREATE ACCOUNT")
    account_number = input("Enter Account Number: ")

    print("\nAccount created successfully.")
    input("Press ENTER to continue...")
    
    new_account = Account(account_number)
    
    return new_account

def deposit_screen():
    print("\nAmount to Deposit")
    amount = int(input("Amount: "))
    return amount

def withdrawl_screen():
    print("\nAmount to Withdraw")
    amount = int(input("Amount: "))
    return amount

def transfer_money_screen():
    print("Amount to Transfer")
    amount = int(input("Amount: "))
    return amount

def check_balance_screen():
    print("Balance: ")
    
    

bank = Bank("Python Bank")
account_A = Account(2)

while True:
    show_menu()
    user_input = int(input("Select a number to continue: "))
    if user_input == 1:
        new_customer = create_customer_screen()
        bank.add_customer(new_customer.customer_id)
    
    elif user_input == 2:
        customer_id = find_customer_screen()
        print(bank.find_customer(customer_id))
        
    elif user_input == 3:
        new_account = create_account_screen()
        new_customer.add_account(new_account) 
        
    elif user_input == 4: 
        amount = deposit_screen()
        print(new_account.deposit(amount))
        
    elif user_input == 5: 
        amount = withdrawl_screen()
        print(new_account.withdraw(amount))
        
    elif user_input == 6:
        amount = transfer_money_screen()
        print(new_account.transfer(amount, account_A))
        
    elif user_input == 7:
        print(new_account.get_balance())
        
    elif user_input == 8:
        new_account.display_transactions_list()
        
    elif user_input == 9:
        print("Menu Closed")
        break
    