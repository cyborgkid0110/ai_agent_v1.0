"""Minimal OpenRouter.ai client for chat completions.

This implementation uses the OpenRouter REST API to call a chat-style model (gpt-oss-120b).
Customize prompt formatting and system messages as needed.
"""
import os
import requests
from typing import List, Dict
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL_NAME

if not OPENROUTER_API_KEY:
    # we do not raise here; user can set before running main.
    pass


def chat(messages: List[Dict[str,str]], temperature: float = 0.0, max_tokens: int = 100000) -> Dict:
    """Send chat messages to OpenRouter and return the JSON response body."""
    url = f"{OPENROUTER_BASE_URL}/v1/chat/completions"
    headers = {
        'Authorization': f'Bearer {OPENROUTER_API_KEY}',
        'Content-Type': 'application/json',
    }
    payload = {
        'model': MODEL_NAME,
        'messages': messages,
        'temperature': temperature,
        'max_tokens': max_tokens,
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=60)
    resp.raise_for_status()
    return resp.json()


def ask_system_user(system_prompt: str, user_prompt: str, **kwargs) -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    r = chat(messages, **kwargs)
    # Attempt to extract reply (OpenAI-like response schema assumed)
    try:
        return r['choices'][0]['message']['content']
    except Exception:
        return str(r)
