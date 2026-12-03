from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from models import Account, SavingsAccount
from storage import load_account, save_account

console = Console()
DATA_FILE = "account.json"


def setup_new_account():
    console.print("[bold cyan]Welcome! Let's set up your wallet account.[/bold cyan]")
    owner = input("Enter account owner name: ").strip() or "User"

    while True:
        acc_type = input("Account type — (1) Checking or (2) Savings: ").strip()
        if acc_type in {"1", "2"}:
            break
        console.print("[red]Please enter 1 or 2.[/red]")

    while True:
        try:
            balance = float(input("Enter initial balance: "))
            if balance < 0:
                raise ValueError("Initial balance cannot be negative.")
            break
        except ValueError as e:
            console.print(f"[red]Invalid input: {e}[/red]")

    if acc_type == "2":
        while True:
            try:
                rate_percent = float(input("Enter annual interest rate (% e.g. 5): "))
                if rate_percent < 0:
                    raise ValueError("Interest rate cannot be negative.")
                break
            except ValueError as e:
                console.print(f"[red]Invalid input: {e}[/red]")
        account = SavingsAccount(owner=owner, balance=balance, interest_rate=rate_percent / 100)
    else:
        account = Account(owner=owner, balance=balance)

    save_account(account, DATA_FILE)
    return account


def show_summary(account):
    acc_label = "Savings Account" if isinstance(account, SavingsAccount) else "Checking Account"
    details = (
        f"[bold]Owner:[/bold] {account.owner}\n"
        f"[bold]Type:[/bold] {acc_label}\n"
        f"[bold]Balance:[/bold] [green]${account.balance:.2f}[/green]"
    )
    if isinstance(account, SavingsAccount):
        details += f"\n[bold]Interest Rate:[/bold] {account.interest_rate * 100:.2f}%"

    console.print(Panel(details, title="Wallet Summary", expand=False))


def show_transactions(account):
    if not account.transactions:
        console.print("[yellow]No transactions recorded yet.[/yellow]")
        return

    table = Table(title="Transaction History")
    table.add_column("Timestamp", style="cyan")
    table.add_column("Type", style="magenta")
    table.add_column("Amount", justify="right", style="green")
    table.add_column("Note", style="white")

    for tx in account.transactions:
        amount_color = "green" if tx.tx_type == "credit" else "red"
        table.add_row(
            tx.timestamp,
            tx.tx_type.upper(),
            f"[{amount_color}]${tx.amount:.2f}[/{amount_color}]",
            tx.note or "-",
        )

    console.print(table)


def main():
    try:
        with open(DATA_FILE, "r", encoding="utf-8"):
            file_exists = True
    except FileNotFoundError:
        file_exists = False

    account = load_account(DATA_FILE) if file_exists else setup_new_account()

    while True:
        console.print("\n")
        show_summary(account)
        console.print("[bold]1.[/bold] Deposit")
        console.print("[bold]2.[/bold] Withdraw")
        console.print("[bold]3.[/bold] View Transactions")

        is_savings = isinstance(account, SavingsAccount)
        if is_savings:
            console.print("[bold]4.[/bold] Apply Interest")
            console.print("[bold]5.[/bold] Exit")
        else:
            console.print("[bold]4.[/bold] Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                amount = float(input("Deposit amount: "))
                note = input("Note (optional): ").strip()
                account.deposit(amount, note=note)
                save_account(account, DATA_FILE)
                console.print("[green]Deposit successful.[/green]")
            except ValueError as e:
                console.print(f"[red]Error: {e}[/red]")

        elif choice == "2":
            try:
                amount = float(input("Withdrawal amount: "))
                note = input("Note (optional): ").strip()
                account.withdraw(amount, note=note)
                save_account(account, DATA_FILE)
                console.print("[green]Withdrawal successful.[/green]")
            except ValueError as e:
                console.print(f"[red]Error: {e}[/red]")

        elif choice == "3":
            show_transactions(account)

        elif choice == "4" and is_savings:
            interest = account.apply_interest()
            save_account(account, DATA_FILE)
            console.print(f"[green]Applied ${interest:.2f} in interest.[/green]")

        elif (choice == "4" and not is_savings) or (choice == "5" and is_savings):
            save_account(account, DATA_FILE)
            console.print("[bold cyan]Saved and exited. Goodbye![/bold cyan]")
            break

        else:
            console.print("[red]Invalid choice. Please try again.[/red]")


if __name__ == "__main__":
    main()