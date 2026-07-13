import csv
import os

FILE_NAME = "attendance.csv"


# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Attendance"])


def add_student():
    name = input("Enter student name: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, "Absent"])

    print(f"{name} added successfully.\n")


def mark_attendance():

    name = input("Enter student name: ")

    rows = []

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:

            if row[0].lower() == name.lower():

                row[1] = "Present"

                found = True

            rows.append(row)

    if found:

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print("Attendance Updated.\n")

    else:

        print("Student not found.\n")


def view_attendance():

    print("\n===== Attendance List =====\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(f"{row[0]:20} {row[1]}")

    print()


while True:

    print("====== Attendance Manager ======")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        mark_attendance()

    elif choice == "3":
        view_attendance()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid Choice.\n")