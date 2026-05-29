from fastapi import FastAPI
from pydantic import BaseModel

from Chatbot import chat_with_bot
from memory import save_chat, get_history

app = FastAPI()


class UserInput(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "AI Chatbot Backend Running"}


@app.post("/chat")
def chat(user_input: UserInput):

    user_message = user_input.message

    # Direct chatbot response (RAG disabled temporarily)
    response = chat_with_bot(user_message)

    save_chat(user_message, response)

    return {
        "response": response
    }


@app.get("/history")
def history():
    return get_history()