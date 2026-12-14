from fastapi import FastAPI, Request
import httpx
import os

app = FastAPI()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

@app.get("/api/health")
async def health():
    return {"key_configured": bool(DEEPSEEK_API_KEY)}

@app.post("/api/generate")
async def generate(request: Request):
    if not DEEPSEEK_API_KEY:
        return {"ok": False, "msg": "DeepSeek Key未配置"}
    body = await request.json()
    prompt = body.get("prompt", "")
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    async with httpx.AsyncClient(timeout=110) as client:
        res = await client.post(DEEPSEEK_URL, headers=headers, json=payload)
        return res.json()
