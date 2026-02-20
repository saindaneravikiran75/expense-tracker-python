import csv
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Description", "Amount"])


def add_expense():
    description = input("Enter expense description: ")
    amount = int(input("Enter expense amount: "))

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([description, amount])

    print("✅ Expense added successfully!\n")


def view_expenses():
    print("\n📋 All Expenses:")
    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            print(f"Description: {row[0]}, Amount: ₹{row[1]}")
    print()


def total_spent():
    total = 0
    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total += int(row[1])

    print(f"\n💰 Total Amount Spent: ₹{total}\n")


def menu():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_spent()
        elif choice == '4':
            print("👋 Program exited")
            break
        else:
            print("❌ Invalid choice. Try again.\n")


menu()