import pandas as pd
import os
from analysis import categorize

# Path setup
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "transactions.csv")

# Read existing data
df = pd.read_csv(DATA_PATH)

# Categorize transactions
df = categorize(df)

print(df)

# Total spending
total_spent = df["amount"].sum()
print("\nTotal spent:", total_spent)

# Spending by category
summary = df.groupby("category")["amount"].sum()
print("\nSpending by category:")
print(summary)

# ---- Add new expense ----
choice = input("\nDo you want to add a new expense? (y/n): ")

if choice.lower() == "y":
    date = input("Date (YYYY-MM-DD): ")
    description = input("Description: ")
    amount = input("Amount: ")

    with open(DATA_PATH, "a") as f:
        f.write(f"\n{date},{description},{amount}")

    print("Expense added successfully!")
