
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

