
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.brain import generate_reply

app = FastAPI(
    title="NEXTGEN AI",
    description="Advanced Open Source AI Model",
    version="1.0.0"
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "name": "NEXTGEN AI",
        "status": "online",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        answer = await generate_reply(request.message)
        return {"reply": answer}
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
