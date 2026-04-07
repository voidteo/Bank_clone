from mybank.storage import save_session, load_accounts
from mybank.models import BankAccount
from mybank.storage import accounts

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
 
    for account in accounts:
        if account.username == username and account.password == password:
            save_session(str(account.id))
            print("Login successful!")
            return 
        
    print("Invalid credentials")
    

def logout():
    save_session(None)
    print("Logged out sucessfully")
    