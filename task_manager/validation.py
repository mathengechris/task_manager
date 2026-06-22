from datetime import datetime

def validate_task_title(title):
    if not title:
        raise ValueError('Title cannot be empty')
    if not isinstance(title, str):
        raise ValueError('Task must be a string')
    if len(title) < 3:
        raise ValueError('Task must be more than 3 characters long')
    return True

def validate_task_description(description):
    if not description or description.strip() == "":
        raise ValueError('Description cannot be empty')
    return True
    
def validate_due_date(due_date):
    if not due_date:
        raise ValueError('Enter a valid date')
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError('Invalid date format. Use YYYY-MM-DD')
    return True