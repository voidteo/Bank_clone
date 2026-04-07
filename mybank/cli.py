from mybank.models import BankAccount
from mybank.storage import save_accounts, load_accounts, load_session, save_transactions, load_transactions
from mybank.auth import login, logout
from mybank.services import get_current_account, create_account, view_all_accounts, search_account
from mybank.storage import accounts


menu_text: str = """===Bank System Menu===================
0.Login
1. Register New Account
2. View All Accounts
3. Search Account
4. Deposit
5. Withdraw
6. View Transactions
7.Delete Account
8.logout
9.Exit
======================================"""


def main_menu():

    global accounts
    loaded = load_accounts()
    accounts.clear()
    accounts.extend([BankAccount.from_dict(a) for a in loaded])
    while True:
        account_id = load_session()
        print(menu_text)
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number")
            continue
        
        protected = [4, 5, 6, 7]
        if choice in protected and not account_id:
            print("Please login first!")
            continue

        if choice == 0:
            login()
        
        elif choice == 1:
            global current_account
            current_account = create_account()
            accounts.append(current_account)
            save_accounts()
            print("=====================================")
            print("Account was created successfully")
            
        elif choice == 2:
            view_all_accounts(accounts)
        elif choice == 3:
            query = input("enter name to search: ")
            search_account(query)
        elif choice == 4:
            account = get_current_account(account_id)
            if account is None:
                print("Account not found")
            else:
                try:
                    amount = int(input("Enter amount: "))
                except ValueError:
                    print("Please enter a valid number")
                    continue
                transaction = account.deposit(amount)
                existing =load_transactions()
                existing.append(transaction.to_dict())
                save_transactions(existing)
                save_accounts()
        elif choice == 5:
            account = get_current_account(account_id)
            if account is None:
                print("Account not found")
            else:
                try:
                    amount = int(input("Enter amount: "))
                except ValueError:
                    print("Please enter a valid number")
                    continue
                transaction = account.withdraw(amount)
                existing = load_transactions()
                existing.append(transaction.to_dict())
                save_transactions(existing)
                save_accounts()
        elif choice == 6:
            account = get_current_account(account_id)
            if account is None:
                print("Account not found")
            else:
                account.view_transactions()
        elif choice == 7:
            account = get_current_account(account_id)
            if account is None:
                print("Account not found")
            else:
                accounts.remove(account)
                logout()
                save_accounts()
        elif choice == 8:
            logout()
        elif choice == 9:
            print("Exit")
            break
        
        input("\nPress enter to continue....")
