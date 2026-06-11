# OpenRouterClient.py
import os
import requests
from typing import Optional


class OpenRouterChatClient:
    """
    A simple OpenRouter-backed client with the same interface as your previous Gemini client.
    .complete(prompt, max_tokens) -> str
    """

    def __init__(self, model: str = "gpt-4o-mini"):
        # Read OpenRouter key from environment
        self._api_key = os.getenv("OPENROUTER_API_KEY")
        if not self._api_key:
            raise RuntimeError("OPENROUTER_API_KEY environment variable is not set.")

        self._model = model
        self._url = "https://openrouter.ai/api/v1/chat/completions"

    def complete(self, prompt: str, max_tokens: Optional[int] = 200) -> str:
        """
        Send a prompt to OpenRouter and return generated text.
        """
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self._model,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "max_tokens": max_tokens or 200
        }

        try:
            resp = requests.post(self._url, headers=headers, json=payload, timeout=30)
        except requests.RequestException as e:
            raise RuntimeError(f"Network error when calling OpenRouter: {e}") from e

        if resp.status_code != 200:
            raise RuntimeError(f"OpenRouter error {resp.status_code}: {resp.text}")

        data = resp.json()
        choice = data.get("choices", [{}])[0]

        # Extract text from OpenRouter response
        text = None
        if isinstance(choice.get("message"), dict):
            text = choice["message"].get("content")

        if not text:
            text = choice.get("text")

        if not text:
            raise RuntimeError("OpenRouter returned no text.")

        return text