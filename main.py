import csv
import os
import math
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# 1. Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# 2. Load all expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# 3. Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# 4. Add expense
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please enter YYYY-MM-DD.")

    category = input("Enter category (Food/Travel/Study/Bills/Fun): ").strip()

    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()

    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))

            if not math.isfinite(amount) or amount < 0:
                print("Amount must be a valid non-negative number.")
                continue

            break

        except ValueError:
            print("Please enter a valid amount.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# 5. Display expenses
def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 85)
    print(f"{'Date':<15}{'Category':<15}{'Description':<30}{'Amount':>15}")
    print("-" * 85)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<30}"
            f"{float(expense['amount']):>15.2f}"
        )

    print("-" * 85)


# 6. View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")
    expenses = load_expenses()
    display_expenses(expenses)


# 7. Filter expenses
def filter_expenses():
    print("\n--- FILTER EXPENSES ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ").strip()
    expenses = load_expenses()

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category
        ]

        display_expenses(filtered)

    elif choice == "2":
        while True:
            month = input("Enter month (YYYY-MM): ")

            try:
                datetime.strptime(month, "%Y-%m")
                break
            except ValueError:
                print("Invalid month! Use YYYY-MM format.")

        filtered = [
            e for e in expenses
            if e["date"][:7] == month
        ]

        display_expenses(filtered)

    else:
        print("Invalid choice!")


# 8. Calculate totals by category
def totals_by_category(expenses):
    totals = defaultdict(float)

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        totals[category] += amount

    return dict(totals)


# 9. Expense summary
def expense_summary():
    print("\n--- EXPENSE SUMMARY ---")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available for summary.")
        return

    totals = totals_by_category(expenses)

    print("\nCategory-wise Spending:")
    print("-" * 35)

    for category, total in sorted(totals.items()):
        print(f"{category:<20} Rs. {total:.2f}")

    grand_total = sum(
        float(e["amount"]) for e in expenses
    )

    biggest = max(
        expenses,
        key=lambda e: float(e["amount"])
    )

    print("-" * 35)
    print(f"Grand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print(f"Date        : {biggest['date']}")
    print(f"Category    : {biggest['category']}")
    print(f"Description : {biggest['description']}")
    print(f"Amount      : Rs. {float(biggest['amount']):.2f}")


# 10. Main menu
def main():
    create_file()

    while True:
        print("\n===================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("===================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")
        print("===================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            print("Your expenses are saved successfully.")
            break

        else:
            print("\nInvalid choice! Please select 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()