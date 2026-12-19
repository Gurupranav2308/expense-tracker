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


def main():
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Exit")
        choice = input("Choose (1-3): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()