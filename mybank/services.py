from mybank.models import BankAccount
from mybank.storage import save_accounts, load_accounts
from mybank.storage import accounts

def create_account() -> BankAccount:
    print("You are going to open new account , enter this fields:")

    username = input("Enter username: ")
    password = input("Enter password: ")
    
    name = input("Enter name: ")
    account_number = input("Enter account number: ")
    balance = int(input("Enter current balance: "))

    new_account: BankAccount = BankAccount(
        name=name,
        account_number=account_number,
        balance=balance,
        username = username,
        password = password,
    )    
    return new_account


def view_all_accounts(accounts):
    print("list of all accounts: ")
    for i, account in enumerate(accounts):
        print(f"{i + 1}. {account.name} - {account.balance}")
    
    


def search_account(query):
    print("=======results==========")
    
    for i, account in enumerate(accounts):
        if query.lower() in  account.name.lower():
            print(f"{i+1}. {str(account.id)} - {account.name} - {account.account_number}")
            return account
    
    return None





def get_current_account(account_id):
    return next((a for a in accounts if str(a.id) == account_id), None)