from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import requests

app = FastAPI(title="Mistral Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    model: str = "mistral"
    messages: List[Message]

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    res = requests.post(
        "http://127.0.0.1:11434/api/chat",
        json={
            "model": request.model,
            "messages": [m.dict() for m in request.messages],
            "stream": False
        },
        timeout=180
    )

    data = res.json()
    return ChatResponse(response=data["message"]["content"])
