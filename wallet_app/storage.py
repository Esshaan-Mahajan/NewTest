import json

from models import Account, Transaction, SavingsAccount

def save_account(account, filename = "account.json"):
    is_savings = isinstance(account, SavingsAccount)
    payload = {
        "account_type": "savings" if is_savings else "checking",
        "owner": account.owner,
        "balance": account.balance,
        "transactions": [tx.to_dict() for tx in account.transactions]
    }

    if is_savings:
        payload["interest_rate"] = account.interest_rate

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def load_account(filename = "account.json"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return Account(owner="Default User", balance=0.0)

    account_type = data.get("account_type", "checking")
    owner = data.get("owner", "Default User")
    balance = data.get("balance", 0.0)

    if account_type == "savings":
        interest_rate = data.get("interest_rate", 0.02)
        account = SavingsAccount(owner=owner, balance=balance, interest_rate=interest_rate)
    else:
        account = Account(owner=owner, balance=balance)

    raw_transactions = data.get("transactions", [])
    account.transactions = [Transaction.from_dict(tx) for tx in raw_transactions]
    return account
    