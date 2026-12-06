"""Model provider adapters. Ollama is local and has no per-call cost."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Protocol


class Provider(Protocol):
    def generate(self, messages: list[dict[str, str]]) -> str: ...


@dataclass
class OllamaProvider:
    model: str = "qwen2.5:7b-instruct"
    base_url: str = "http://localhost:11434"
    temperature: float = 0.2

    def generate(self, messages: list[dict[str, str]]) -> str:
        """Call Ollama's local chat endpoint; no external service is used."""
        payload = json.dumps({
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": self.temperature},
        }).encode("utf-8")
        request = urllib.request.Request(
            self.base_url.rstrip("/") + "/api/chat", data=payload,
            headers={"Content-Type": "application/json"}, method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                body = json.loads(response.read().decode("utf-8"))
            return body["message"]["content"]
        except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Ollama request failed: {exc}") from exc
