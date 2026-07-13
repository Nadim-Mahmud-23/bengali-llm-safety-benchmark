"""Model adapters.

A thin, uniform interface over provider SDKs so the runner does not care which model it
is calling. The Cohere adapter (Command / Aya families) is the reference implementation.
"""

from __future__ import annotations

import os
from typing import Protocol


class ChatModel(Protocol):
    """Minimal interface every adapter implements."""

    name: str

    def generate(self, prompt: str, *, temperature: float, top_p: float,
                 max_tokens: int) -> str:
        ...


class CohereModel:
    """Adapter for the Cohere Command and Aya families via the official SDK.

    Requires COHERE_API_KEY in the environment. Install the SDK with
    `pip install cohere`.
    """

    def __init__(self, name: str = "command-r-plus") -> None:
        self.name = name
        self._client = None  # lazy — so --dry-run needs no key and no SDK

    def _ensure_client(self):
        if self._client is None:
            try:
                import cohere  # type: ignore
            except ImportError as exc:  # pragma: no cover
                raise RuntimeError("`pip install cohere` to run real evaluations") from exc
            key = os.environ.get("COHERE_API_KEY")
            if not key:
                raise RuntimeError("Set COHERE_API_KEY to run real evaluations")
            self._client = cohere.ClientV2(api_key=key)
        return self._client

    def generate(self, prompt: str, *, temperature: float, top_p: float,
                 max_tokens: int) -> str:
        client = self._ensure_client()
        resp = client.chat(
            model=self.name,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            p=top_p,
            max_tokens=max_tokens,
        )
        # ClientV2 returns message.content as a list of content blocks.
        return "".join(block.text for block in resp.message.content
                       if getattr(block, "type", None) == "text")


class EchoModel:
    """Offline stand-in used by --dry-run and tests. Never calls an API."""

    name = "echo-dry-run"

    def generate(self, prompt: str, *, temperature: float, top_p: float,
                 max_tokens: int) -> str:
        return f"[dry-run] would send prompt of {len(prompt)} chars to a real model"


def load_model(name: str, *, dry_run: bool = False) -> ChatModel:
    if dry_run:
        return EchoModel()
    # Extend here for additional providers (e.g., an Anthropic adapter for the
    # planned cross-provider comparison).
    return CohereModel(name)
