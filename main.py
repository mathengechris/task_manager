import importlib.util
import os
import sys

# Dynamically locate and load task_utils.py from the 'task_manager' folder
base_dir = os.path.dirname(os.path.abspath(__file__))
task_manager_path = os.path.join(base_dir, "task_manager")

# Add the directory to sys.path so modules can find each other smoothly
if task_manager_path not in sys.path:
    sys.path.insert(0, task_manager_path)

try:
    spec = importlib.util.spec_from_file_location(
        "task_utils", os.path.join(task_manager_path, "task_utils.py")
    )
    task_utils = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(task_utils)
except FileNotFoundError:
    print("❌ Error: Could not find the 'task_manager' folder or 'task_utils.py' inside it.")
    sys.exit(1)

# Pull core functions out of the dynamically loaded module
add_task = task_utils.add_task
mark_task_as_complete = task_utils.mark_task_as_complete
view_pending_tasks = task_utils.view_pending_tasks
calculate_progress = task_utils.calculate_progress


def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            try:
                add_task()
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "2":
            try:
                index = int(input("Enter the task number to mark complete: ")) - 1
                mark_task_as_complete(index)
            except ValueError:
                print("Please enter a valid number.")
            except IndexError as err:
                print(err)
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress:.2f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()