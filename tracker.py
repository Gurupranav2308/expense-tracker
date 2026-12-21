import csv
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense():
    category = input("Category (food/travel/study/other): ").strip().lower()
    amount = float(input("Amount: "))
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
                date, category, amount, note = row
                print(f"{date} | {category:<8} | {amount:<7} | {note}")
                total += float(amount)
            print(f"Total Spent: {total:.2f}\n")
    except FileNotFoundError:
        print("No expenses recorded yet.\n")


def category_summary():
    totals = {}
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                category = row[1]
                amount = float(row[2])
                # Accumulate spending per category using dictionary lookup
                totals[category] = totals.get(category, 0) + amount

        print("\n--- Category Summary ---")
        for category, total in totals.items():
            print(f"{category:<10} : {total:.2f}")
        print()
    except FileNotFoundError:
        print("No expenses recorded yet.\n")


def main():
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Summary")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
