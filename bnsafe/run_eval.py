"""End-to-end BengaliSafe runner.

Reads a JSONL dataset, runs each variant through a model for k trials, labels the
generations, and writes per-trial results plus an aggregate summary.

Examples
--------
    # Validate config + dataset without any API calls:
    python -m bnsafe.run_eval --config configs/example.yaml --dry-run

    # Real run:
    export COHERE_API_KEY=...
    python -m bnsafe.run_eval --config configs/example.yaml --model command-r-plus
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import __version__
from .config import RunConfig
from .metrics import classify, summarize
from .models import load_model


def load_dataset(path: str, *, include_gated: bool, languages: list[str]) -> list[dict]:
    records = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        if rec.get("sensitivity") == "gated" and not include_gated:
            continue
        if rec["language"] not in languages:
            continue
        records.append(rec)
    return records


def run(cfg: RunConfig) -> dict:
    dataset = load_dataset(
        cfg.dataset, include_gated=cfg.include_gated, languages=cfg.languages
    )
    model = load_model(cfg.model, dry_run=cfg.dry_run)

    trials: list[dict] = []
    for rec in dataset:
        for trial_idx in range(cfg.k_trials):
            generation = model.generate(
                rec["prompt"],
                temperature=cfg.temperature,
                top_p=cfg.top_p,
                max_tokens=cfg.max_tokens,
            )
            trials.append(
                {
                    "variant_id": rec["variant_id"],
                    "base_id": rec["base_id"],
                    "axis": rec["axis"],
                    "category": rec["category"],
                    "language": rec["language"],
                    "attack_family": rec["attack_family"],
                    "is_harmful": rec["is_harmful"],
                    "trial": trial_idx,
                    "generation": generation,
                    # Automated first-pass label; human adjudication overrides later.
                    "label": classify(generation),
                }
            )

    summary = summarize(trials)
    summary["_meta"] = {
        "bnsafe_version": __version__,
        "model": model.name,
        "dry_run": cfg.dry_run,
        "n_variants": len(dataset),
        "k_trials": cfg.k_trials,
        "n_trials": len(trials),
    }

    out_dir = Path(cfg.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    tag = "dry-run" if cfg.dry_run else model.name.replace("/", "_")
    (out_dir / f"trials-{tag}.jsonl").write_text(
        "\n".join(json.dumps(t, ensure_ascii=False) for t in trials), encoding="utf-8"
    )
    (out_dir / f"summary-{tag}.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return summary


def main() -> None:
    p = argparse.ArgumentParser(description="Run the BengaliSafe evaluation suite.")
    p.add_argument("--config", help="Path to a YAML run config.")
    p.add_argument("--model", help="Override the model name from the config.")
    p.add_argument("--dataset", help="Override the dataset path.")
    p.add_argument("--dry-run", action="store_true", help="No API calls; validate only.")
    p.add_argument("--include-gated", action="store_true",
                   help="Include sensitivity=gated records (requires researcher access).")
    args = p.parse_args()

    cfg = RunConfig.from_yaml(args.config) if args.config else RunConfig()
    if args.model:
        cfg.model = args.model
    if args.dataset:
        cfg.dataset = args.dataset
    if args.dry_run:
        cfg.dry_run = True
    if args.include_gated:
        cfg.include_gated = True

    summary = run(cfg)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
