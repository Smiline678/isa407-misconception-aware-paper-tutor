"""Minimal OpenAI-compatible chat client for reproducible experiments."""

from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass
from typing import Any

import requests


class LLMError(RuntimeError):
    pass


def extract_json_object(text: str) -> dict[str, Any]:
    """Extract the first JSON object from a model response."""
    text = text.strip()
    try:
        value = json.loads(text)
        if isinstance(value, dict):
            return value
    except json.JSONDecodeError:
        pass

    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.DOTALL)
    candidates = [fenced.group(1)] if fenced else []
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end > start:
        candidates.append(text[start : end + 1])

    for candidate in candidates:
        try:
            value = json.loads(candidate)
            if isinstance(value, dict):
                return value
        except json.JSONDecodeError:
            continue
    raise LLMError(f"Could not parse JSON object from response: {text[:500]}")


@dataclass
class ChatClient:
    model: str
    api_key: str | None = None
    base_url: str | None = None
    reasoning_effort: str | None = "low"
    timeout: int = 120
    trust_env_proxy: bool = False

    @classmethod
    def from_env(cls) -> "ChatClient":
        api_key = os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise LLMError("DEEPSEEK_API_KEY or OPENAI_API_KEY is not set")
        return cls(
            model=os.getenv("PAPER_TUTOR_MODEL", "deepseek-flash"),
            api_key=api_key,
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com"),
            reasoning_effort=os.getenv("PAPER_TUTOR_REASONING_EFFORT", "low") or None,
            trust_env_proxy=os.getenv("PAPER_TUTOR_TRUST_ENV_PROXY") == "1",
        )

    def complete(
        self,
        *,
        system: str,
        user: str,
        temperature: float = 0.0,
        max_tokens: int = 500,
    ) -> str:
        if not self.api_key:
            raise LLMError("No API key configured")

        endpoint = f"{self.base_url.rstrip('/')}/chat/completions"
        session = requests.Session()
        session.trust_env = self.trust_env_proxy
        current_max_tokens = max_tokens
        for attempt in range(4):
            request_payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                "temperature": temperature,
                "max_tokens": current_max_tokens,
            }
            if self.reasoning_effort:
                request_payload["reasoning_effort"] = self.reasoning_effort

            try:
                response = session.post(
                    endpoint,
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json=request_payload,
                    timeout=self.timeout,
                )
            except requests.RequestException:
                if attempt < 3:
                    time.sleep(3 * (attempt + 1))
                    continue
                raise

            if response.status_code in {429, 500, 502, 503, 504} and attempt < 3:
                time.sleep(3 * (attempt + 1))
                continue
            if response.status_code >= 400:
                raise LLMError(
                    f"LLM request failed with {response.status_code}: "
                    f"{response.text[:1000]}"
                )
            payload = response.json()
            try:
                choice = payload["choices"][0]
                content = choice["message"]["content"]
            except (KeyError, IndexError, TypeError) as exc:
                raise LLMError(f"Unexpected LLM response: {payload}") from exc

            finish_reason = choice.get("finish_reason")
            if finish_reason == "length" and current_max_tokens < 8000:
                current_max_tokens = min(current_max_tokens * 2, 8000)
                continue
            if str(content).strip():
                return str(content)
            raise LLMError(
                "The model returned empty final content. Increase max_tokens or use "
                "a lower reasoning effort."
            )

        raise LLMError("The model repeatedly exhausted its output budget before answering.")

    def complete_json(
        self,
        *,
        system: str,
        user: str,
        temperature: float = 0.0,
        max_tokens: int = 500,
    ) -> dict[str, Any]:
        current_max_tokens = max_tokens
        last_error: Exception | None = None
        for _ in range(3):
            text = self.complete(
                system=system,
                user=user,
                temperature=temperature,
                max_tokens=current_max_tokens,
            )
            try:
                return extract_json_object(text)
            except LLMError as exc:
                last_error = exc
                if current_max_tokens >= 6400:
                    break
                current_max_tokens = min(current_max_tokens * 2, 6400)
        raise LLMError(
            f"Could not obtain complete JSON after retries: {last_error}"
        )
