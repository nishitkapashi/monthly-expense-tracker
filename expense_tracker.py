from datetime import date
import json

total_expenses = []

def add_expense():
    try:
        amount = float(input("enter amount spend: "))
    except ValueError:
        print("invalid amount")
        return

    category = input("enter category:")
    today_str = str(date.today())

    expense = {
        "amount": amount,
        "category": category,
        "date": today_str
    }

    total_expenses.append(expense)
    save_expenses(total_expenses)
    print("expense added\n")


def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)


def load_expenses():
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        print("no previous expenses found. Starting fresh")
        return []


def monthly_expense():
    month_exp = {}
    for exp in total_expenses:
        month = exp["date"][:7]

        if month not in month_exp:
            month_exp[month] = []

        month_exp[month].append(exp)

    return month_exp


def clear_expenses():
    global total_expenses
    confirmation = input("are you sure you want to clear the expenses data? (y/n): ")

    if confirmation.lower() == 'y':
        total_expenses = []
        with open("expenses.json", "w") as f:
            json.dump([], f)
        print("Expenses data cleared.")
    else:
        print("clear operation canceled.")


def view_month_expenses():
    month = input("enter the month (YYYY-MM): ")
    month_expenses = monthly_expense()

    if month in month_expenses:
        print(f"expenses for {month}:")
        total_for_month = 0

        for exp in month_expenses[month]:
            print(f"Category: {exp['category']} , Amount: {exp['amount']}, Date: {exp['date']}")
            total_for_month += exp['amount']

        print(f"Total expense for {month} : {total_for_month}")
    else:
        print(f"No expense found for {month}")


def main():
    global total_expenses
    total_expenses = load_expenses()

    while True:
        print("\nMonthly Expense Tracker")
        print("1. Add Expense")
        print("2. View Monthly Expenses")
        print("3. Clear Data")
        print("4. Exit")

        choice = input("enter your choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_month_expenses()
        elif choice == '3':
            clear_expenses()
        elif choice == '4':
            print("exiting the program....")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
