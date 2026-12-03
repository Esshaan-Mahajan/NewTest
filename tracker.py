import json
expenses = [ {"item": "cofee", "amount": 3.5, "category": "food"}, {"item": "book", "amount": 12.99, "category": "education"}, {"item": "movie ticket", "amount": 10.0, "category": "entertainment"} ]

def add_expense(expenses):
    item = input("Enter item: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    new_expense = {"item": item, "amount": amount, "category": category}
    expenses.append(new_expense)
    return expenses

def view_expenses(expenses):
    print("Expenses:")
    total_amount = sum(expense['amount'] for expense in expenses)
    print(f"Total Amount Spent: ${total_amount:.2f}")
    for expense in expenses:

        print(f"Item: {expense['item']}, Amount: ${expense['amount']:.2f}, Category: {expense['category']}")

def filter_by_category(expenses):
    category = input("Enter category to filter by: ")
    
    filtered_expenses = [expense for expense in expenses if expense['category'] == category]
    print(filtered_expenses)

def save_expenses(expenses, filename = "expenses.json"):
    with open(filename, 'w') as f:
        json.dump(expenses, f)

def load_expenses(expenses, filename = "expenses.json"):
    try:
        with open(filename, 'r') as f:
            expenses = json.load(f)
    except FileNotFoundError:
        print("No saved expenses found.")


if __name__ == "__main__":
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Save Expenses")
        print("5. Load Expenses")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            expenses = add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            filter_by_category(expenses)
        elif choice == '4':
            save_expenses(expenses)
            print("Expenses saved.")
        elif choice == '5':
            load_expenses(expenses)
            print("Expenses loaded.")
        elif choice == '6':
            break
        else:
            print("Invalid choice. Please try again.")
    