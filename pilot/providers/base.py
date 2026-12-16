"""Base provider interface - all providers must implement generate()."""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class GenerationResult:
    """Uniform result returned by every provider."""
    text: str
    status: str = "ok"
    error_message: Optional[str] = None
    model: Optional[str] = None
    model_version: Optional[str] = None
    finish_reason: Optional[str] = None
    raw_response: Optional[dict] = None
    metadata: dict = field(default_factory=dict)


class BaseProvider:
    """Interface every provider must implement."""
    name: str = "base"

    def generate(self, prompt, **kwargs):
        raise NotImplementedError
