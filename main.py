from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from simple_agent import agent
import os
from dotenv import load_dotenv

# טעינת משתני סביבה
load_dotenv()

app = FastAPI(title="Smart Task Manager", description="מנהל משימות חכם עם AI Agent")

# הוספת CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    message: str

class MessageResponse(BaseModel):
    response: str

@app.post("/api/chat", response_model=MessageResponse)
async def chat_with_agent(request: MessageRequest):
    """
    נקודת קצה לצ'אט עם ה-Agent החכם
    """
    try:
        response = agent(request.message)
        return MessageResponse(response=response)
    except Exception as e:
        return MessageResponse(response=f"מצטער, הייתה שגיאה: {str(e)}")

@app.get("/")
async def root():
    return {"message": "Smart Task Manager API is running! 🤖"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=3002)