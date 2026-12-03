from datetime import datetime



class Transaction:
    def __init__(self, amount, tx_type, note=" ", timestamp = None):
        self.amount = float(amount)
        self.tx_type = tx_type  # 'credit' or 'debit'
        self.note = note
        self.timestamp = timestamp or datetime.now().isoformat(timespec = "seconds")

    def __str__(self):
        note_part = f" ({self.note})" if self.note else ""
        return f"[{self.timestamp}] {self.tx_type.upper()}: ${self.amount:.2f}{note_part}"

    def to_dict(self):
        return {
            "amount": self.amount,
            "tx_type": self.tx_type,
            "note": self.note,
            "timestamp": self.timestamp
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            amount=data["amount"],
            tx_type=data["tx_type"],
            note=data.get("note", ""),
            timestamp=data.get("timestamp")
        )

class Account:
    def __init__(self, owner, balance = 0.0):
        self.owner = owner
        self.balance = float(balance)
        self.transactions = []

    def deposit(self, amount, note =""):
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self.transactions.append(Transaction(amount=amount, tx_type="credit", note=note))

    def withdraw(self,amount, note =""):
        amount = float(amount)
        if amount<=0:
            raise ValueError("withrawal amount must be positive:")
        if amount>self.balance:
            raise ValueError("Insufficient funds for withdrawal.")

        self.balance -= amount
        self.transactions.append(Transaction(amount=amount, tx_type="debit", note=note))



class SavingsAccount(Account):
    def __init__(self, owner, balance = 0.0, interest_rate = 0.02):
        super().__init__(owner, balance)
        self.interest_rate = float(interest_rate)

    def apply_interest(self, note = "interest applied"):
        interest = self.balance * self.interest_rate
        self.balance += interest
        self.transactions.append(Transaction(amount=interest, tx_type="credit", note=note))
        return interest