# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from rag import ask_question
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse


app = FastAPI(
    title="LLM Chatbot API",
    description="Chatbot ระบบ RAG ด้วย LangChain + OpenAI + FastAPI",
    version="1.0"
)

# รับข้อมูลจาก client
class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"message": "ระบบ Chatbot พร้อมทำงาน"}

@app.post("/chat")
def chat(req: QuestionRequest):
    answer = ask_question(req.question)
    return {"question": req.question, "answer": answer}

# เสิร์ฟโฟลเดอร์ static
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/chat-ui")
def chat_ui():
    return FileResponse("static/chat.html")
