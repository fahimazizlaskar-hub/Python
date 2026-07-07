# ==============================
# Student Management System
# Made by: Fahim Aziz Laskar
# ==============================

students = []

def add_student():
    print("\n------ Add Student ------")

    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Age": age,
        "Course": course
    }

    students.append(student)

    print("\nStudent Added Successfully!")


def view_students():

    print("\n------ Student List ------")

    if len(students) == 0:
        print("No student found.")
        return

    for student in students:
        print("----------------------------")
        print("Roll   :", student["Roll"])
        print("Name   :", student["Name"])
        print("Age    :", student["Age"])
        print("Course :", student["Course"])


def search_student():

    roll = input("\nEnter Roll Number: ")

    for student in students:
        if student["Roll"] == roll:
            print("\nStudent Found")
            print("--------------------")
            print("Roll   :", student["Roll"])
            print("Name   :", student["Name"])
            print("Age    :", student["Age"])
            print("Course :", student["Course"])
            return

    print("Student Not Found")


def update_student():

    roll = input("\nEnter Roll Number to Update: ")

    for student in students:

        if student["Roll"] == roll:

            student["Name"] = input("New Name: ")
            student["Age"] = input("New Age: ")
            student["Course"] = input("New Course: ")

            print("\nStudent Updated Successfully!")
            return

    print("Student Not Found")


def delete_student():

    roll = input("\nEnter Roll Number to Delete: ")

    for student in students:

        if student["Roll"] == roll:

            students.remove(student)

            print("Student Deleted Successfully!")
            return

    print("Student Not Found")


while True:

    print("\n===============================")
    print(" STUDENT MANAGEMENT SYSTEM ")
    print("===============================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice!")
        