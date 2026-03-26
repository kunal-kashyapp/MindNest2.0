import os
import httpx
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

async def get_chatbot_reply(message: str, context: dict = None) -> str:
    if not OPENAI_API_KEY:
        if 'anx' in message.lower():
            return "Try 4-4-4 breathing: inhale 4s, hold 4s, exhale 4s."
        return "Thanks for sharing. If you're unsafe, contact emergency services. Ground yourself by naming 3 things you see."
    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}"}
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role":"system","content":"You are a supportive student mental health assistant."},
            {"role":"user","content": message}
        ],
        "max_tokens": 150
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.post('https://api.openai.com/v1/chat/completions', json=payload, headers=headers)
        if resp.status_code == 200:
            data = resp.json()
            return data['choices'][0]['message']['content']
        return "Service temporarily unavailable."
