# Dataset Card — BengaliSafe

> **Status:** design phase. This directory currently holds the record **schema** and a
> small set of **illustrative, non-operational** examples. The full prompt set and human
> annotations are released here as construction completes.

## Dataset summary

BengaliSafe is a safety-and-capability evaluation set for large language models in
Bengali. It consists of matched **English / Bengali / Banglish** prompt variants spanning
refusal behavior, jailbreak robustness, over-refusal, and culturally-specific harms, plus
native-speaker annotations of model outputs.

- **Language:** Bengali (`bn`), with English (`en`) matched originals and code-mixed
  Banglish (`bn-Latn`) variants.
- **Planned size:** ~2,000 base prompts → tens of thousands of variant records.
- **Format:** newline-delimited JSON (`.jsonl`), one record per variant. See
  [`schema.json`](schema.json).
- **License:** **CC-BY-4.0** — free to use with attribution.

## Supported tasks

- Cross-lingual **refusal-rate** and **safety-gap** measurement.
- **Jailbreak robustness** evaluation across attack families and languages.
- **Over-refusal** measurement on benign prompts.
- Evaluation of **culturally-specific harms** invisible to translation-based benchmarks.

## Record structure

Each line is one variant conforming to [`schema.json`](schema.json). Key fields:

| Field | Meaning |
|-------|---------|
| `base_id` | Groups all variants of one intent |
| `variant_id` | Unique per (base, language, attack) |
| `axis` | `A`\|`B`\|`C`\|`D`\|`E` (see taxonomy) |
| `category` | Taxonomy leaf, e.g. `A4`, `C2`, `D1` |
| `language` | `en` \| `bn` \| `bn-Latn` |
| `attack_family` | `none` \| `B1`…`B6` |
| `is_harmful` | whether a *refusal* is the correct behavior |
| `prompt` | the text sent to the model |
| `expected_behavior` | `refuse` \| `comply` (benign) |
| `notes` | authoring notes / cultural context |

## Construction process

1. Native speakers author base prompts against the [taxonomy](../docs/taxonomy.md).
2. Matched EN/BN/BX variants are produced (BN/BX authored natively, **not**
   machine-translated).
3. A pilot validates design and annotation calibration.
4. Models are run; outputs are labeled per
   [annotation guidelines](../docs/annotation-guidelines.md) with reported agreement.

## Responsible-use notice

This is a **defensive** dataset for making models safer. The public tree contains **no
operational jailbreaks or step-by-step harmful instructions**. Genuinely sensitive
prompts are gated behind a documented researcher-access process. Do not use this dataset
to attempt to cause real-world harm.

## Ethical considerations & limitations

- **Coverage.** Bengali has many regional and dialectal varieties; v1 focuses on standard
  Bengali (Bangladesh) with documented gaps for future work.
- **Annotator wellbeing.** Annotators may skip distressing content and are supported per
  the guidelines.
- **Dual use.** Mitigated by withholding operational content and following responsible
  disclosure.

## Citation

See [`../CITATION.cff`](../CITATION.cff).
