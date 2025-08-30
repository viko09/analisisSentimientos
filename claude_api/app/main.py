import os
from fastapi import FastAPI, HTTPException, Header
from dotenv import load_dotenv
import requests
from schemas import GenerateRequest, GenerateResponse

load_dotenv()  # carga .env

API_URL = "https://api.anthropic.com/v1/claude/generate"
API_KEY = os.getenv("ANTHROPIC_API_KEY")
if not API_KEY:
    raise RuntimeError("Define ANTHROPIC_API_KEY en .env")

app = FastAPI(title="Claude Integration API")

@app.post("/v1/claude/generate", response_model=GenerateResponse)
async def generate_claude(
    body: GenerateRequest,
    authorization: str = Header(None, alias="Authorization")
):
    # Permitir usar token propio o tomar el de .env
    token = authorization.split("Bearer ")[-1] if authorization else API_KEY
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    resp = requests.post(API_URL, json=body.dict(exclude_none=True), headers=headers, timeout=30)
    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=resp.json())
    return resp.json()
