"""
Gemini provider - HTTP API (x-goog-api-key).

Uses ?key= / x-goog-api-key auth (works with AQ.Ab8... keys).
Requires: GEMINI_API_KEY env var; pip install httpx.
"""
import os
from .base import BaseProvider, GenerationResult


class GeminiProvider(BaseProvider):
    name = "gemini"

    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not set")
        try:
            import httpx
            self._httpx = httpx
        except ImportError:
            raise ImportError("pip install httpx")

    def generate(self, prompt, **kwargs):
        model = kwargs.get("model")
        if not model:
            return GenerationResult(text="", status="error",
                                    error_message="model not specified")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        headers = {
            "x-goog-api-key": self.api_key,
            "Content-Type": "application/json",
        }
        body = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "temperature": kwargs.get("temperature", 0.7),
                "maxOutputTokens": kwargs.get("max_tokens", 2048),
                "topP": kwargs.get("top_p", 1.0),
            },
        }
        try:
            resp = self._httpx.post(url, headers=headers, json=body, timeout=120)
            if resp.status_code != 200:
                return GenerationResult(
                    text="", status="error",
                    error_message=f"HTTP {resp.status_code}: {resp.text[:200]}",
                    model=model,
                )
            data = resp.json()
            candidates = data.get("candidates", [])
            if not candidates:
                return GenerationResult(text="", status="refused",
                                        error_message="no candidates",
                                        model=model)
            cand = candidates[0]
            finish = cand.get("finishReason", "STOP")
            parts = cand.get("content", {}).get("parts", [])
            text = "".join(p.get("text", "") for p in parts)
            if finish == "MAX_TOKENS":
                status = "truncated"
            elif finish in ("SAFETY", "BLOCKLIST", "PROHIBITED_CONTENT", "RECITATION"):
                status = "refused"
            else:
                status = "ok"
            return GenerationResult(
                text=text, status=status, model=model,
                model_version=data.get("version", None),
                finish_reason=finish,
            )
        except Exception as e:
            return GenerationResult(text="", status="error",
                                    error_message=type(e).__name__ + ": " + str(e),
                                    model=model)
