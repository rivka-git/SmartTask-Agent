"""
Tools Schema - תיאור מפורט של כלי המערכת עבור ה-AI Agent
"""

TOOLS_SCHEMA = {
    "get_tasks": {
        "description": "שליפת רשימת משימות עם אפשרות סינון",
        "parameters": {
            "status": {
                "type": "string",
                "description": "סטטוס המשימה לסינון",
                "enum": ["ממתין", "בביצוע", "הושלם"],
                "required": False
            },
            "task_type": {
                "type": "string", 
                "description": "סוג המשימה לסינון",
                "enum": ["עבודה", "אישי", "כללי"],
                "required": False
            }
        },
        "returns": "רשימת משימות (list)",
        "examples": [
            "הראי לי את המשימות",
            "מה יש לי ביומן?",
            "איזה משימות יש לי?"
        ]
    },
    
    "add_task": {
        "description": "הוספת משימה חדשה למערכת",
        "parameters": {
            "title": {
                "type": "string",
                "description": "כותרת המשימה - חלץ רק את הפעולה הראשית",
                "required": True,
                "extraction_rules": [
                    "הסר מילות יחס: אני, צריכה, רוצה, שתזכיר לי",
                    "הסר ביטויי רגש: אוף, אין לי כח",
                    "הסר זמנים ספציפיים: בחמש, בשש, בבוקר",
                    "השאר רק את הפעולה והמטרה: ללכת לרופא, לקנות חלב"
                ]
            },
            "start_date": {
                "type": "string",
                "description": "תאריך התחלת המשימה בפורמט YYYY-MM-DD",
                "required": False,
                "default": "היום",
                "date_mapping": {
                    "מחר": "tomorrow",
                    "היום": "today", 
                    "אתמול": "yesterday",
                    "בשבוע הבא": "next_week"
                }
            },
            "description": {
                "type": "string",
                "description": "תיאור מפורט של המשימה",
                "required": False
            },
            "task_type": {
                "type": "string",
                "description": "סוג המשימה",
                "enum": ["עבודה", "אישי", "כללי"],
                "default": "כללי",
                "required": False
            }
        },
        "returns": "אובייקט המשימה החדשה",
        "examples": [
            "אני צריכה ללכת לרופא מחר",
            "תזכיר לי לקנות חלב",
            "אוף אין לי כח אני צריכה שתזכיר לי ללכת לישון מחר בחמש"
        ]
    },
    
    "delete_task": {
        "description": "מחיקת משימה מהמערכת",
        "parameters": {
            "task_id": {
                "type": "integer",
                "description": "מזהה המשימה למחיקה",
                "required": True,
                "extraction_rules": [
                    "אם המשתמש אומר 'האחרונה' - קח את המשימה עם ה-ID הגבוה ביותר",
                    "אם המשתמש מזכיר שם משימה - חפש לפי כותרת",
                    "אם אין פרטים - מחק את המשימה האחרונה"
                ]
            }
        },
        "returns": "אישור מחיקה (boolean)",
        "examples": [
            "מחקי את המשימה האחרונה",
            "בטלי את המשימה של הרופא", 
            "לא צריך יותר את המשימה הזו"
        ]
    },
    
    "update_task": {
        "description": "עדכון משימה קיימת",
        "parameters": {
            "task_id": {
                "type": "integer", 
                "description": "מזהה המשימה לעדכון",
                "required": True
            },
            "title": {
                "type": "string",
                "description": "כותרת חדשה למשימה",
                "required": False
            },
            "status": {
                "type": "string",
                "description": "סטטוס חדש למשימה",
                "enum": ["ממתין", "בביצוע", "הושלם"],
                "required": False
            },
            "start_date": {
                "type": "string",
                "description": "תאריך חדש למשימה",
                "required": False
            },
            "description": {
                "type": "string",
                "description": "תיאור חדש למשימה", 
                "required": False
            }
        },
        "returns": "אובייקט המשימה המעודכנת",
        "examples": [
            "עדכני את המשימה לשבוע הבא",
            "שני את המשימה של הרופא לרופא שיניים",
            "סמני את המשימה כהושלמה"
        ]
    }
}

def get_tools_description() -> str:
    """מחזיר תיאור מפורט של הכלים עבור ה-AI"""
    return f"""
Available Tools:

1. get_tasks() - {TOOLS_SCHEMA['get_tasks']['description']}
   Examples: {', '.join(TOOLS_SCHEMA['get_tasks']['examples'])}

2. add_task(title, start_date) - {TOOLS_SCHEMA['add_task']['description']}
   Title extraction rules: {TOOLS_SCHEMA['add_task']['parameters']['title']['extraction_rules']}
   Examples: {', '.join(TOOLS_SCHEMA['add_task']['examples'])}

3. delete_task(task_id) - {TOOLS_SCHEMA['delete_task']['description']}
   ID extraction: {TOOLS_SCHEMA['delete_task']['parameters']['task_id']['extraction_rules']}
   Examples: {', '.join(TOOLS_SCHEMA['delete_task']['examples'])}

4. update_task(task_id, **kwargs) - {TOOLS_SCHEMA['update_task']['description']}
   Examples: {', '.join(TOOLS_SCHEMA['update_task']['examples'])}
"""