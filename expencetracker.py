# Personal Expense Tracker

expenses = []

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    
    expenses.append({
        "date": date,
        "category": category,
        "amount": amount
    })
    
    print("Expense added successfully!\n")

def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return

    print("\nRecorded Expenses:")
    for expense in expenses:
        print(f"Date: {expense['date']}, "
              f"Category: {expense['category']}, "
              f"Amount: ₹{expense['amount']}")
    print()

def calculate_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Monthly Expenses: ₹{total}\n")

def category_summary():
    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\nCategory-wise Summary:")
    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")
    print()

while True:
    print("===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expenses")
    print("4. Category-wise Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        calculate_total()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        print("Exiting Program...")
        break
    else:
        print("Invalid choice! Please try again.\n")