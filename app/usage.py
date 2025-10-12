import requests
from config import CEREBRAS_MODEL, CEREBRAS_API_KEY

url = "https://api.cerebras.ai/v1/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {CEREBRAS_API_KEY}",
}
body = {
    "model": CEREBRAS_MODEL,
    "stream": False,
    "messages": [{"content": "Hello!", "role": "user"}],
    "temperature": 0,
    "max_completion_tokens": -1,
    "seed": 0,
    "top_p": 1
}
resp = requests.post(url, json=body, headers=headers)

# Print response and headers
print("Status:", resp.status_code)
print("Body:", resp.json())

# Get rate-limit headers
headers_to_check = [
    "x-ratelimit-limit-requests-day",
    "x-ratelimit-remaining-requests-day",
    "x-ratelimit-reset-requests-day",
    "x-ratelimit-limit-tokens-minute",
    "x-ratelimit-remaining-tokens-minute",
    "x-ratelimit-reset-tokens-minute"
]
for h in headers_to_check:
    if h in resp.headers:
        print(f"{h}: {resp.headers[h]}")
    else:
        print(f"{h}: (not provided)")
