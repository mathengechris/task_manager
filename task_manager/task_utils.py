from validation import (
    validate_task_title, 
    validate_task_description, 
    validate_due_date
)

tasks_list = []

def add_task():
    name = input("Enter task name: ")
    validate_task_title(name)
    
    description = input("Enter task description: ")
    validate_task_description(description)
    
    due_date = input("Enter due date (YYYY-MM-DD): ")
    validate_due_date(due_date)
    
    priority = input("Enter priority (1-5): ")
    try:
        priority = int(priority)
        if priority < 1 or priority > 5:
            raise ValueError("Priority must be between 1 and 5.")
    except ValueError:
        raise ValueError("Priority must be a valid integer between 1 and 5.")
    
    task = {
        "title": name,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "completed": False
    }
    
    tasks_list.append(task)
    print("Task added successfully!")

def mark_task_as_complete(index):
    if index < 0 or index >= len(tasks_list):
        raise IndexError("Task number does not exist.")
    tasks_list[index]["completed"] = True
    print("Task marked as complete!")

def view_pending_tasks():
    pending_exists = False
    for i, task in enumerate(tasks_list):
        if not task["completed"]:
            print(f"{i + 1}. {task['title']} - Due: {task['due_date']} [Priority: {task['priority']}]")
            pending_exists = True
    if not pending_exists:
        print("No pending tasks found.")

def calculate_progress():
    if not tasks_list:
        return 0.0
    completed_count = sum(1 for task in tasks_list if task["completed"])
    return (completed_count / len(tasks_list)) * 100