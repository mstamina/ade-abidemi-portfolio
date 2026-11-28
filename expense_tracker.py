
import json
import os

FILE = "transactions.json"

transactions = []

print("STAMINA EXPENSE TRACKER")
print("Python backend project started!")

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []

def save_data():
    with open(FILE, "w") as file:
        json.dump(transactions, file, indent=4)

transactions = load_data()

print("Storage system ready!")
def add_transaction():
    description = input("Description: ")
    amount = float(input("Amount in Naira: "))
    category = input("Category: ")

    print("1. Income")
    print("2. Expense")

    choice = input("Choose transaction type: ")

    if choice == "1":
        transaction_type = "income"
    elif choice == "2":
        transaction_type = "expense"
    else:
        print("Invalid choice")
        return

    transactions.append({
        "description": description,
        "amount": amount,
        "category": category,
        "type": transaction_type
    })

    save_data()
    print("Transaction saved!")

def show_summary():
    income = sum(
        t["amount"] for t in transactions
        if t["type"] == "income"
    )

    expenses = sum(
        t["amount"] for t in transactions
        if t["type"] == "expense"
    )

    print("\n===== ACCOUNT SUMMARY =====")
    print("Total Income: ₦", income)
    print("Total Expenses: ₦", expenses)
    print("Available Balance: ₦", income - expenses)

while True:
    print("\nSTAMINA EXPENSE TRACKER")
    print("1. Add transaction")
    print("2. View account summary")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_transaction()

    elif choice == "2":
        show_summary()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option")



