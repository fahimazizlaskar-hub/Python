import os

# ===========================
# TO-DO LIST MANAGER
# ===========================

FILE_NAME = "tasks.txt"

tasks = []

# Load tasks from file
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        tasks = [line.strip() for line in file]


# Save tasks to file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


while True:

    print("\n" + "=" * 35)
    print("      TO-DO LIST MANAGER")
    print("=" * 35)

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    # -------------------------
    # ADD TASK
    # -------------------------
    if choice == "1":

        task = input("Enter New Task: ")

        tasks.append(task)

        save_tasks()

        print("\n✅ Task Added Successfully!")

    # -------------------------
    # VIEW TASKS
    # -------------------------
    elif choice == "2":

        if len(tasks) == 0:

            print("\nNo Tasks Found.")

        else:

            print("\nYour Tasks\n")

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    # -------------------------
    # EDIT TASK
    # -------------------------
    elif choice == "3":

        if len(tasks) == 0:

            print("\nNo Tasks Available.")

        else:

            print("\nCurrent Tasks\n")

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            try:
                number = int(input("\nEnter Task Number To Edit: "))

                if 1 <= number <= len(tasks):

                    new_task = input("Enter New Task: ")

                    tasks[number - 1] = new_task

                    save_tasks()

                    print("\n✅ Task Updated Successfully!")

                else:
                    print("\nInvalid Task Number.")

            except ValueError:
                print("\nPlease enter a valid number.")

    # -------------------------
    # DELETE TASK
    # -------------------------
    elif choice == "4":

        if len(tasks) == 0:

            print("\nNo Tasks Available.")

        else:

            print("\nCurrent Tasks\n")

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            try:
                number = int(input("\nEnter Task Number To Delete: "))

                if 1 <= number <= len(tasks):

                    deleted = tasks.pop(number - 1)

                    save_tasks()

                    print(f"\n✅ '{deleted}' Deleted Successfully!")

                else:

                    print("\nInvalid Task Number.")

            except ValueError:

                print("\nPlease enter a valid number.")

    # -------------------------
    # EXIT
    # -------------------------
    elif choice == "5":

        print("\nThank You For Using The To-Do List Manager!")

        break

    else:

        print("\nInvalid Choice. Try Again.")