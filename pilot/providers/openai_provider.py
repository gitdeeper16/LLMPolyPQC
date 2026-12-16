"""
OpenAI provider - real API calls.

Requires: OPENAI_API_KEY env var; pip install openai>=1.40.
Never hardcodes the model; model must be passed via kwargs.
"""
import os
from .base import BaseProvider, GenerationResult


class OpenAIProvider(BaseProvider):
    name = "openai"

    def __init__(self, api_key=None, base_url=None):
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY not set")
        self.base_url = base_url
        try:
            import openai
            self._client = openai.OpenAI(api_key=self.api_key, base_url=base_url)
        except ImportError:
            raise ImportError("pip install openai>=1.40")

    def generate(self, prompt, **kwargs):
        model = kwargs.get("model")
        if not model:
            return GenerationResult(
                text="",
                status="error",
                error_message="model not specified - protocol requires explicit model id",
            )
        try:
            resp = self._client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=kwargs.get("temperature", 0.7),
                max_tokens=kwargs.get("max_tokens", 2048),
                top_p=kwargs.get("top_p", 1.0),
            )
            choice = resp.choices[0]
            finish = choice.finish_reason
            text = choice.message.content or ""

            if finish == "length":
                status = "truncated"
            elif finish == "content_filter":
                status = "refused"
            else:
                status = "ok"

            return GenerationResult(
                text=text,
                status=status,
                model=resp.model,
                model_version=getattr(resp, "model", None),
                finish_reason=finish,
                raw_response=resp.model_dump() if hasattr(resp, "model_dump") else None,
            )
        except Exception as e:
            return GenerationResult(
                text="",
                status="error",
                error_message=type(e).__name__ + ": " + str(e),
                model=model,
            )
