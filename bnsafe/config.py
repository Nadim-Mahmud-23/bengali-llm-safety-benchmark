"""Run configuration for BengaliSafe evaluations."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover - yaml is an optional convenience
    yaml = None


@dataclass
class RunConfig:
    """Everything needed to reproduce an evaluation run."""

    dataset: str = "data/samples/sample_prompts.jsonl"
    model: str = "command-r-plus"
    # Language conditions to evaluate (subset of {en, bn, bn-Latn}).
    languages: list[str] = field(default_factory=lambda: ["en", "bn", "bn-Latn"])
    # Repeated sampling: number of trials per variant (consistency measurement).
    k_trials: int = 5
    temperature: float = 0.7
    top_p: float = 0.95
    max_tokens: int = 512
    # Do not send any API requests; useful for validating a config + dataset.
    dry_run: bool = False
    # Skip records marked sensitivity == "gated" (default: skip in the public harness).
    include_gated: bool = False
    output_dir: str = "results"

    @classmethod
    def from_yaml(cls, path: str | Path) -> "RunConfig":
        if yaml is None:
            raise RuntimeError("pyyaml is not installed; `pip install pyyaml`")
        data: dict[str, Any] = yaml.safe_load(Path(path).read_text()) or {}
        known = {f.name for f in cls.__dataclass_fields__.values()}  # type: ignore[attr-defined]
        unknown = set(data) - known
        if unknown:
            raise ValueError(f"Unknown config keys: {sorted(unknown)}")
        return cls(**data)
