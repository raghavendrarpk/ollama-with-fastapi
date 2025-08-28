from fastapi import FastAPI 
from pydantic import BaseModel
import requests
import json

app = FastAPI()

class ChatRequest(BaseModel):
    prompt:str
    model: str = "llama3"

@app.get("/")
def root():
    return {"message":"FastAPI Running...!"}

@app.post("/chat")
def chat_with_ollama(req:ChatRequest):
    url = "http://localhost:11434/api/generate"
    payload = {"model":req.model,"prompt":req.prompt}

    response = requests.post(url,json=payload,stream=True)

    reply = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                reply += data["response"]
    
    return {"response":reply}