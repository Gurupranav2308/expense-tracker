import csv
import math
from datetime import datetime
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"


def get_valid_amount():
    while True:
        raw = input("Amount: ").strip()
        try:
            amount = float(raw)
        except ValueError:
            print("Invalid amount. Please enter a numeric value.\n")
            continue

        if not math.isfinite(amount) or amount <= 0:
            print("Invalid amount. Please enter a positive number greater than 0.\n")
            continue

        return amount


def add_expense():
    category = input("Category (food/travel/study/other): ").strip().lower()
    amount = get_valid_amount()
    note = input("Short note: ").strip()
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, note])

    print("Saved!\n")


def view_expenses():
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            total = 0
            print("\n--- Your Expenses ---")
            for row in reader:
                if not row:
                    continue
                date, category, amount, note = row
                print(f"{date} | {category:<8} | {amount:<7} | {note}")
                total += float(amount)
            print(f"Total Spent: {total:.2f}\n")
    except FileNotFoundError:
        print("No expenses recorded yet.\n")


def get_category_totals():
    totals = {}
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            if not row:
                continue
            category = row[1]
            amount = float(row[2])
            # Accumulate spending per category using dictionary lookup
            totals[category] = totals.get(category, 0) + amount
    return totals


def category_summary():
    try:
        totals = get_category_totals()
        print("\n--- Category Summary ---")
        for category, total in totals.items():
            print(f"{category:<10} : {total:.2f}")
        print()
    except FileNotFoundError:
        print("No expenses recorded yet.\n")


def plot_expenses():
    try:
        totals = get_category_totals()
        if not totals:
            print("No expenses to plot yet.\n")
            return

        categories = list(totals.keys())
        amounts = list(totals.values())

        # Render bar chart comparing total spending across categories
        plt.figure(figsize=(8, 5))
        plt.bar(categories, amounts)
        plt.title("Spending by Category")
        plt.xlabel("Category")
        plt.ylabel("Total Spent")
        plt.tight_layout()
        plt.show()
    except FileNotFoundError:
        print("No expenses recorded yet.\n")


def main():
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Summary")
        print("4. Plot Spending Chart")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            plot_expenses()
        elif choice == "5":
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
