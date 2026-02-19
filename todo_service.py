from typing import List, Dict, Optional
from datetime import datetime

# מאגר המשימות (במקום מסד נתונים)
tasks_db = []
task_counter = 1

def get_tasks(status: Optional[str] = None, task_type: Optional[str] = None) -> List[Dict]:
    """שליפת משימות עם סינונים שונים"""
    filtered_tasks = tasks_db
    
    if status:
        filtered_tasks = [task for task in filtered_tasks if task['status'] == status]
    
    if task_type:
        filtered_tasks = [task for task in filtered_tasks if task['type'] == task_type]
    
    return filtered_tasks

def add_task(title: str, description: str = "", task_type: str = "כללי", 
             start_date: str = None, end_date: str = None) -> Dict:
    """הוספת משימה חדשה"""
    global task_counter
    
    new_task = {
        "id": task_counter,
        "title": title,
        "description": description,
        "type": task_type,
        "start_date": start_date or datetime.now().strftime("%Y-%m-%d"),
        "end_date": end_date,
        "status": "ממתין",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    tasks_db.append(new_task)
    task_counter += 1
    
    return new_task

def update_task(task_id: int, **kwargs) -> Optional[Dict]:
    """עדכון משימה קיימת"""
    for task in tasks_db:
        if task['id'] == task_id:
            for key, value in kwargs.items():
                if key in task:
                    task[key] = value
            return task
    return None

def delete_task(task_id: int) -> bool:
    """מחיקת משימה"""
    global tasks_db
    initial_length = len(tasks_db)
    tasks_db = [task for task in tasks_db if task['id'] != task_id]
    return len(tasks_db) < initial_length