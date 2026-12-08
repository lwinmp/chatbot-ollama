import os
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from ollama import AsyncClient

app = FastAPI()
ollama_client = AsyncClient()

#APP_PASSWORD = os.getenv("1234", "4321")

class ChatRequest(BaseModel):
    messages: list[dict]
    model: str = "gemma4:12b"
    think: bool = False

@app.get("/")
async def serve_ui():
    return FileResponse("index.html")

@app.post("/api/chat")
async def chat_stream(req: ChatRequest, authorization: str = Header(None)):
    if authorization != f"Bearer {APP_PASSWORD}":
        raise HTTPException(status_code=401, detail="Invalid password")

    async def token_generator():
        stream = await ollama_client.chat(
            model=req.model,
            messages=req.messages,
            stream=True,
            think=req.think,
            options={"num_ctx": 32768},
        )
        async for chunk in stream:
            if chunk.message.content:
                yield chunk.message.content

    return StreamingResponse(token_generator(), media_type="text/plain")