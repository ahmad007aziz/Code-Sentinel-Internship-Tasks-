# Task-3: To-Do-list

# Importing JSON module to read/write tasks in JSON file
import json

# -------------------- Load Tasks --------------------
def load_task():
    """Load tasks from 'tasks.json' file if it exists,
       otherwise return an empty list."""
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)  # Load tasks from JSON file
    except (FileNotFoundError, json.JSONDecodeError):
        return []  # Return empty list if file not found or JSON error

# -------------------- Save Tasks --------------------
def save_task(tasks):
    """Save the current list of tasks into 'tasks.json' file."""
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)  # Save with proper formatting
        print("Task Saved Successfully!")

# -------------------- Display Tasks --------------------
def display_task(tasks):
    """Display all tasks in the to-do list."""
    if not tasks:  # If no tasks found
        print("No Tasks Found!")
        return
    print(f"\n--- Your To-do-List ---")
    for i, task in enumerate(tasks, start=1):  # Enumerate tasks with numbering
        print(f"{i}. {task}")

# -------------------- Add Task --------------------
def add_task(tasks):
    """Add a new task to the list."""
    task = input("Enter a New Task: ")
    tasks.append(task)  # Append new task
    save_task(tasks)  # Save updated list
    print(f"{task} has been added successfully!")

# -------------------- Remove Task --------------------
def remove_task(tasks):
    """Remove a task from the list by selecting its number."""
    display_task(tasks)  # Show tasks before removing
    if not tasks:
        return

    try:
        task_number = int(input("Enter the Task Number to remove the Task: "))
        if 1 <= task_number <= len(tasks):  # Check valid range
            removed_task = tasks.pop(task_number - 1)  # Remove selected task
            save_task(tasks)  # Save updated list
            print(f"{removed_task} has been Removed!")
        else:
            print("Invalid Task Number!")
    except ValueError:
        print("Invalid input! Please enter a valid Number.")

# -------------------- Main To-Do Program --------------------
def To_Do():
    """Main function to run the To-Do list app with menu options."""
    tasks = load_task()  # Load tasks when program starts

    while True:
        # Display menu
        print(f"\n--- Menu ---")
        print("1. Add a New Task")
        print("2. Remove a Task")
        print("3. Display all Tasks")
        print("4. Exit")

        choice = input("Enter Your Choice: ")
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            remove_task(tasks)
        elif choice == "3":
            display_task(tasks)
        elif choice == "4":
            print("Exiting the Program!")
            break  # Exit loop and program
        else:
            print("Invalid Choice! Please Enter Again")

# -------------------- Program Entry Point --------------------
if __name__ == "__main__":
    To_Do()  # Run the to-do list app
