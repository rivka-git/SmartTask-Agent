# Smart Task Manager 🤖

מערכת חכמה לניהול משימות עם AI Agent שמבין שפה טבעית בעברית.

## 🎯 מטרת הפרויקט

הפרויקט מדגים איך לבנות AI Agent חכם שמבין בקשות בשפה טבעית ומבצע פעולות על מסד נתונים. במקום ממשק מורכב עם כפתורים, המשתמש פשוט כותב מה הוא רוצה והמערכת מבינה ומבצעת.

## 🏗️ ארכיטקטורה

### Backend (Python + FastAPI)
- **Agent Layer**: `simple_agent.py` - מנתח בקשות עם Gemini AI
- **Business Logic**: `todo_service.py` - פונקציות ניהול משימות
- **API Layer**: `main.py` - שרת FastAPI עם CORS

### Frontend (HTML + JavaScript)
- **UI**: `client.html` - ממשק צ'אט פשוט וחכם

### AI Integration
- **Google Gemini 2.5 Flash** - לניתוח שפה טבעית וקבלת החלטות
- **Function Calling Pattern** - הAI מחליט איזה פונקציה להפעיל ועם איזה פרמטרים

## 🚀 התקנה והרצה

### דרישות מקדימות
- Python 3.8+
- Google Gemini API Key

### שלבי התקנה

1. **שכפול הפרויקט**
```bash
git clone <repository-url>
cd SmartTask-Agent
```

2. **התקנת תלויות**
```bash
pip install -r requirements.txt
```

3. **הגדרת API Key**

צור קובץ `.env` בתיקיית הפרויקט:
```env
GEMINI_API_KEY="your-api-key-here"
```

**איך לקבל API Key:**
- לך ל-https://aistudio.google.com/app/apikey
- התחבר עם חשבון Google
- צור API Key חדש
- העתק את המפתח לקובץ `.env`

4. **הרצת השרת**
```bash
python main.py
```

5. **פתיחת הממשק**
פתח את `client.html` בדפדפן

## 💬 דוגמאות שימוש

### הוספת משימות
- "אני צריכה ללכת לרופא מחר בשלוש"
- "תזכיר לי לקנות חלב היום"
- "אני רוצה ללכת לחדר כושר בשבוע הבא"

### הצגת משימות
- "הראי לי את המשימות שלי"
- "מה יש לי ביומן?"
- "איזה משימות יש לי?"

### מחיקת משימות
- "מחקי את המשימה האחרונה"
- "בטלי את המשימה של הרופא"
- "לא צריך יותר את המשימה הזו"

## 🔧 מבנה הקוד

### `simple_agent.py`
```python
def agent(query: str) -> str:
    # 1. שליחה ל-Gemini לקבלת החלטה
    # 2. הפעלת הפונקציה המתאימה
    # 3. החזרת תגובה ידידותית
```

### `todo_service.py`
- `get_tasks()` - שליפת כל המשימות
- `add_task(title, start_date)` - הוספת משימה
- `delete_task(task_id)` - מחיקת משימה
- `update_task(task_id, **kwargs)` - עדכון משימה

### `main.py`
- FastAPI server עם endpoint יחיד: `/api/chat`
- CORS middleware לחיבור מהדפדפן

## 🤖 איך ה-AI עובד

1. **קבלת בקשה**: המשתמש כותב בשפה טבעית
2. **ניתוח**: Gemini מנתח את הבקשה ומחליט איזה פונקציה להפעיל
3. **הפעלה**: המערכת מפעילה את הפונקציה עם הפרמטרים הנכונים
4. **תגובה**: Gemini מנסח תגובה ידידותית למשתמש

## 📁 קבצים

```
SmartTask-Agent/
├── .env                 # מפתח API (לא נכלל בגיט)
├── client.html          # ממשק משתמש
├── main.py             # שרת FastAPI
├── simple_agent.py     # AI Agent
├── todo_service.py     # לוגיקת משימות
├── requirements.txt    # תלויות Python
└── README.md          # מדריך זה
```

## 🔒 אבטחה

- מפתח ה-API נשמר בקובץ `.env` ולא מועלה לגיט
- השרת רץ על localhost בלבד
- אין אחסון קבוע - המשימות נמחקות בסגירת השרת

## 🛠️ פיתוח נוסף

### הוספת פיצ'רים
- שמירה במסד נתונים (SQLite/PostgreSQL)
- אימות משתמשים
- תזכורות עם זמנים
- קטגוריות משימות

### שיפור ה-AI
- הוספת context memory
- תמיכה בשפות נוספות
- ניתוח רגשות

## 📄 רישיון

MIT License - ראה קובץ LICENSE לפרטים

## 🤝 תרומה

מוזמנים לפתוח Issues ו-Pull Requests!

---

**נוצר עם ❤️ ו-AI**