import csv
import os

FILE_NAME = "expenses.csv"

# Ensure file exists
def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Amount", "Category", "Note"])  # header row


# Add a new expense
def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    note = input("Enter note (optional): ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, note])

    print("\nExpense added successfully!\n")


# View all expenses
def view_expenses():
    print("\n----- All Expenses -----")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
    print("------------------------\n")


# View total amount spent
def total_spent():
    total = 0
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            total += float(row[0])

    print(f"\nTotal Amount Spent: ₹{total}\n")


# View spending by category
def category_spending():
    category = input("Enter category to check: ")
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if row[1].lower() == category.lower():
                total += float(row[0])

    print(f"\nTotal spent on {category}: ₹{total}\n")


# Main CLI application
def main():
    init_file()
    print("=== Expense Tracker ===")

    while True:
        print("\nChoose an option:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spent")
        print("4. View Spending by Category")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_spent()
        elif choice == "4":
            category_spending()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()
