import os
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(title='NEXUS AI Vision', version='1.0.0-rc.1')

class Message(BaseModel):
    role: Literal['user', 'assistant']
    content: str = Field(min_length=1, max_length=12000)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    model: str = Field(default_factory=lambda: os.getenv('OLLAMA_MODEL', 'llama3.2'), min_length=1, max_length=200)
    history: list[Message] = Field(default_factory=list, max_length=40)

def endpoint(path: str) -> str:
    return os.getenv('OLLAMA_URL', 'http://127.0.0.1:11434').rstrip('/') + path

@app.get('/health')
def health():
    return {'status': 'ok', 'version': '1.0.0-rc.1'}

@app.get('/api/v1/models')
async def models():
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get(endpoint('/api/tags'))
            response.raise_for_status()
            return {'models': [m['name'] for m in response.json()['models']]}
    except (httpx.HTTPError, KeyError, ValueError, TypeError):
        raise HTTPException(502, 'Ollama no disponible')

@app.post('/api/v1/chat')
async def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(422, "Mensaje vacio")
    messages = [{'role': 'system', 'content': 'You are NEXUS AI, a helpful assistant. Respond in the user language.'}]
    messages += [m.model_dump() for m in request.history]
    messages.append({'role': 'user', 'content': request.message})
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(endpoint('/api/chat'), json={'model': request.model, 'stream': False, 'messages': messages})
            response.raise_for_status()
            return {'reply': response.json()['message']['content']}
    except (httpx.HTTPError, KeyError, ValueError, TypeError):
        raise HTTPException(502, 'No se pudo obtener respuesta de Ollama')


DIST = Path(__file__).resolve().parents[1] / "frontend" / "dist"
if DIST.is_dir():
    app.mount("/", StaticFiles(directory=DIST, html=True), name="frontend")
