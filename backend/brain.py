
import os
import httpx

MODEL_BASE_URL = os.getenv("MODEL_BASE_URL", "")
MODEL_API_KEY = os.getenv("MODEL_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "")

SYSTEM_PROMPT = """
You are NEXTGEN AI, an advanced intelligent assistant.
You can communicate in Hindi and English.
You are helpful, accurate, logical and skilled at coding.
Explain complex topics clearly.
Never claim to perform an action you have not performed.
"""


async def generate_reply(message, history=None):
    if not message.strip():
        return "कृपया अपना सवाल लिखें।"

    if not MODEL_BASE_URL or not MODEL_API_KEY or not MODEL_NAME:
        return (
            "NEXTGEN AI तैयार है, लेकिन अभी AI मॉडल कनेक्ट नहीं हुआ है। "
            "MODEL_BASE_URL, MODEL_API_KEY और MODEL_NAME सेट करें।"
        )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    if history:
        messages.extend(history[-10:])

    messages.append({
        "role": "user",
        "content": message
    })

    url = MODEL_BASE_URL.rstrip("/") + "/chat/completions"

    headers = {
        "Authorization": f"Bearer {MODEL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": 0.7
    }

    async with httpx.AsyncClient(timeout=90) as client:
        response = await client.post(
            url,
            headers=headers,
            json=payload
        )

        response.raise_for_status()
        data = response.json()

    return data["choices"][0]["message"]["content"]
