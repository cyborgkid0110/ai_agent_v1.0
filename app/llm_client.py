"""
Minimal Cerebras.ai client for chat completions.

This implementation uses the Cerebras Cloud SDK to call a chat-style model (e.g., gpt-oss-120b).
Compatible interface with previous OpenRouter version.
"""

import os
from typing import List, Dict, Generator, Optional
from cerebras.cloud.sdk import Cerebras
from config import CEREBRAS_API_KEY, CEREBRAS_MODEL

MODEL_NAME = CEREBRAS_MODEL

if not CEREBRAS_API_KEY:
    raise EnvironmentError("CEREBRAS_API_KEY not set in environment variables or .env file.")

# Initialize Cerebras client
client = Cerebras(api_key=CEREBRAS_API_KEY)


def chat(
    messages: List[Dict[str, str]],
    temperature: float = 0.7,
    max_tokens: int = 4096,
    stream: bool = False,
    top_p: float = 0.9,
    reasoning_effort: str = "medium",
) -> Optional[Dict]:
    """
    Send chat messages to Cerebras API.
    Supports both streaming and non-streaming responses.
    """
    completion = client.chat.completions.create(
        messages=messages,
        model=MODEL_NAME,
        stream=stream,
        max_completion_tokens=max_tokens,
        temperature=temperature,
        top_p=top_p,
        reasoning_effort=reasoning_effort,
    )

    if stream:
        # Return generator of text chunks
        def _stream_gen() -> Generator[str, None, None]:
            for chunk in completion:
                delta = chunk.choices[0].delta
                if delta and delta.content:
                    yield delta.content
        return _stream_gen()
    else:
        return completion


def ask_system_user(system_prompt: str, user_prompt: str, **kwargs) -> str:
    """
    Wrapper for simple system+user prompt pair.
    If stream=True in kwargs, prints as stream.
    """
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    stream = kwargs.pop("stream", False)
    response = chat(messages, stream=stream, **kwargs)

    if stream:
        output = ""
        for chunk in response:
            print(chunk, end="", flush=True)
            output += chunk
        return output
    else:
        # Non-streaming response (standard format)
        try:
            return response.choices[0].message.content
        except Exception:
            return str(response)
