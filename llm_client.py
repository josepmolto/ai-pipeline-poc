import os
from typing import Any

import requests


class LLMApiClient:
    """Cliente sencillo para un endpoint compatible con Chat Completions."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str,
        timeout_seconds: float = 30.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout_seconds = timeout_seconds
        self.session = requests.Session()

    @classmethod
    def from_env(cls) -> "LLMApiClient":
        base_url = os.getenv("LLM_BASE_URL", "").strip()
        api_key = os.getenv("LLM_API_KEY", "").strip()
        model = os.getenv("LLM_MODEL", "").strip()
        timeout_raw = os.getenv("LLM_TIMEOUT_SECONDS", "30").strip()

        if not base_url:
            raise ValueError("Falta la variable de entorno LLM_BASE_URL.")
        if not model:
            raise ValueError("Falta la variable de entorno LLM_MODEL.")

        return cls(
            base_url=base_url,
            api_key=api_key,
            model=model,
            timeout_seconds=float(timeout_raw),
        )

    def chat(self, system_prompt: str, user_prompt: str) -> str:
        endpoint = f"{self.base_url}/chat/completions"
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        payload = {
            "model": self.model,
            "temperature": 1,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }

        response = self.session.post(
            endpoint,
            json=payload,
            headers=headers,
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()

        data: dict[str, Any] = response.json()
        choices = data.get("choices", [])
        if not choices:
            raise ValueError("La respuesta del modelo no contiene choices.")

        message = choices[0].get("message", {})
        content = message.get("content", "")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("La respuesta del modelo no contiene texto util.")

        return content.strip()
