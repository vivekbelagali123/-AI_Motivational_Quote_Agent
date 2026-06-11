import os
import requests

key = os.getenv("OPENROUTER_API_KEY")
print("KEY FOUND:", bool(key))

resp = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    },
    json={
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "Say Hello OpenRouter"}],
        "max_tokens": 20
    }
)

print("STATUS CODE:", resp.status_code)
print("RESPONSE:", resp.text)