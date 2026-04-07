import json
from mybank.models import BankAccount

accounts: list[BankAccount] = []

def save_accounts():
    data = [account.to_dict() for account in accounts]
    with open("data/accounts.json", "w") as f:
        json.dump(data, f, indent=4)        


def load_accounts():
    with open("data/accounts.json", "r") as f:
        data = json.load(f)
        return data
    

def save_session(account_id):
    data = {"account_id": account_id, "expires_at": None}
    with open("data/session.json", "w") as f:
        json.dump(data, f, indent=4)
        
def load_session():
    with open("data/session.json", "r") as f:
        data =  json.load(f)
    return data["account_id"]


def save_transactions(transactions):
    with open("data/transactions.json", "w") as f:
        json.dump(transactions, f, indent=4)


def load_transactions():
    with open("data/transactions.json", "r") as f:
        return  json.load(f)