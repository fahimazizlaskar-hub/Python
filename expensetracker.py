import csv
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Amount"])


# Add Expense
def add_expense():
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([category, amount])

    print("Expense Added Successfully!\n")


# View Expenses
def view_expenses():
    print("\n====== EXPENSE LIST ======\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        count = 1

        for row in reader:
            print(f"{count}. {row[0]} - ₹{row[1]}")
            count += 1

    print()


# Total Expense
def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            total += float(row[1])

    print(f"\nTotal Expense = ₹{total}\n")


# Delete Expense
def delete_expense():

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = list(csv.reader(file))

    header = reader[0]
    data = reader[1:]

    if len(data) == 0:
        print("No expenses found.\n")
        return

    print("\nExpenses\n")

    for i, row in enumerate(data, start=1):
        print(f"{i}. {row[0]} - ₹{row[1]}")

    choice = int(input("\nEnter expense number to delete: "))

    if 1 <= choice <= len(data):
        data.pop(choice - 1)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(data)

        print("Expense Deleted Successfully!\n")

    else:
        print("Invalid Choice\n")


# Main Menu
while True:

    print("======== EXPENSE TRACKER ========")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice\n")