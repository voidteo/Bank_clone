import uuid
from datetime import datetime

class Transaction:
    def __init__(
        self,
        action_type: str,
        sender_name: str = None,
        receiver_name: str = None,
        amount: int = 0,
        status: str = "pending",
    ):
        self.id = uuid.uuid4()
        self.action_type = action_type
        self.sender_name = sender_name
        self.receiver_name = receiver_name
        self.amount = amount
        self.status = status
        self.created_at = datetime.now()
        
    def to_dict(self):
        return {
            "id": str(self.id),
            "action_type": self.action_type,
            "sender_name": self.sender_name,
            "receiver_name": self.receiver_name,
            "amount": self.amount,
            "status": self.status,
            "created_at": str(self.created_at)
            
        }

    def __str__(self):
        return f"Transaction<id>={str(self.id)}, <type>={self.action_type}, <amount>={self.amount}"
    
    
class BankAccount:
    def __init__(self, name: str, account_number: str, username, password, balance: int = 0):
        self.id = uuid.uuid4()
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.created_at = datetime.now()
        self.transactions = []
        self.username = username
        self.password = password


    def deposit(self, amount):
        self.balance+=amount
        transaction = Transaction(
            action_type="deposit",
            receiver_name = self.name,
            amount=amount,
            status="completed"
        )
        self.transactions.append(transaction)
        print(f"Deposited {amount} successfully. New balance: {self.balance}")
        return transaction
    
    def withdraw(self, amount: int):
        if amount > self.balance:
            print("Insufficient funds")
            return 
        else:
            self.balance-=amount
            
        transaction = Transaction(
            action_type="withdraw",
            sender_name=self.name,
            amount = amount,
            status="completed"
        )
        
        self.transactions.append(transaction)
        print(f"withdrawn: {amount}. New balance: {self.balance}")
        return transaction
        
    
    def view_transactions(self):
        for transaction in self.transactions:
            print(transaction)  


    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "account_number": self.account_number,
            "balance": self.balance,
            "username": self.username,
            "password": self.password,
            "created_at": str(self.created_at)
        }
        
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name = data["name"],
            account_number = data["account_number"],
            balance = data["balance"],
            username = data["username"],
            password = data["password"]
        )
    

    def __str__(self):
        return f"BankAccount:<{self.name}>"


