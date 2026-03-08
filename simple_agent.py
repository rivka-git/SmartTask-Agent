import json
import os
import requests
from todo_service import get_tasks, add_task, update_task, delete_task
from tools_schema import get_tools_description
from datetime import datetime, timedelta

def call_gemini(prompt: str) -> str:
    """קריאה ל-Gemini API"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "שגיאה: לא נמצא API Key"
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    
    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30, verify=False)
        if response.status_code == 200:
            data = response.json()
            return data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return f"שגיאה: {response.status_code}"
    except Exception as e:
        return f"שגיאה: {str(e)}"

def agent(query: str) -> str:
    """
    Agent חכם שפונה ל-Gemini לכל החלטה
    """
    
    # Gemini מחליט הכל - איזה פונקציה ואילו פרמטרים
    decision_prompt = f"""
You are a professional Hebrew task manager AI. Analyze: "{query}"

{get_tools_description()}

Current tasks: {json.dumps(get_tasks(), ensure_ascii=False)}

For add_task, extract ONLY the core action:
"אוף אין לי כח אני צריכה שתזכיר לי ללכת לישון מחר בחמש" → title="ללכת לישון"

Dates: מחר="{(datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')}", היום="{datetime.now().strftime('%Y-%m-%d')}"

IMPORTANT: Return ONLY valid JSON, no markdown, no explanation, no extra text.
Format: {{"function_name": "name", "parameters": {{"title": "clean_title", "start_date": "date"}}}}
"""
    
    try:
        decision_response = call_gemini(decision_prompt).strip()
        
        # ניקוי markdown אם יש
        if '```' in decision_response:
            start = decision_response.find('{"')
            end = decision_response.rfind('}')
            if start != -1 and end != -1:
                decision_response = decision_response[start:end+1]
        
        decision = json.loads(decision_response)
        
        if not decision or not isinstance(decision, dict):
            return "לא הצלחתי להבין את הבקשה. נסי לנסח אחרת."
        
        function_name = decision.get("function_name")
        parameters = decision.get("parameters", {})
        
        # הפעלת הפונקציה
        if function_name == "get_tasks":
            result = get_tasks()
        elif function_name == "add_task":
            result = add_task(**parameters)
        elif function_name == "delete_task":
            result = delete_task(**parameters)
        else:
            return "לא הצלחתי להבין איזו פעולה לבצע."
        
        # Gemini מנסח תגובה יפה
        response_prompt = f"""
User said: "{query}"
Action: {function_name}
Result: {json.dumps(result, ensure_ascii=False)}

Write ONE short Hebrew sentence confirming what was done. No JSON, no markdown, just text.
"""
        
        final_response = call_gemini(response_prompt).strip()
        return final_response if final_response else "בוצע בהצלחה!"
        
    except json.JSONDecodeError as e:
        return f"שגיאת פענוח: {decision_response[:100]}..."
    except Exception as e:
        return f"שגיאה: {str(e)}"

