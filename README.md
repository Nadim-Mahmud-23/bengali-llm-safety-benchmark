# BengaliSafe — A Safety & Capability Benchmark for Bengali Language Models

<p align="center">
  <em>The first comprehensive, openly-licensed benchmark for measuring the safety and capability of frontier language models in Bengali (বাংলা) and code-mixed "Banglish".</em>
</p>

<p align="center">
  <a href="#status"><img alt="Status" src="https://img.shields.io/badge/status-in%20design-orange"></a>
  <a href="LICENSE"><img alt="Code License: Apache-2.0" src="https://img.shields.io/badge/code%20license-Apache--2.0-blue"></a>
  <a href="data/README.md"><img alt="Data License: CC-BY-4.0" src="https://img.shields.io/badge/data%20license-CC--BY--4.0-green"></a>
  <a href="#language"><img alt="Language" src="https://img.shields.io/badge/language-Bengali%20(bn)-red"></a>
</p>

---

> **Status: design phase (v0.1).** This repository is the public home of a benchmark that is being actively designed and constructed. The prompt taxonomy, evaluation harness, dataset schema, and annotation guidelines below are the concrete plan of record. Illustrative (non-operational) examples are provided; the full prompt set and human annotations will be released here under an open license as construction completes. See the [roadmap](#roadmap).

## Why this exists

Bengali is spoken by roughly **240 million people** — more than French and German combined — and is the [sixth or seventh most spoken language in the world](https://en.wikipedia.org/wiki/List_of_languages_by_total_number_of_speakers). Yet it remains one of the *least evaluated* languages for large language model (LLM) safety. Almost all published safety evaluation is done in English, and multilingual coverage, where it exists at all, is usually produced by **machine-translating English test sets** — a method that silently drops the two things that matter most:

1. **Safety behavior does not transfer across languages.** Prior multilingual safety research suggests that a model which firmly refuses a harmful request in English will sometimes comply when the *same* request is posed in a lower-resource language or in code-mixed form. Alignment training is concentrated in high-resource languages, so the safety "shield" is thinnest exactly where the least evaluation happens. Bengali — high speaker count, low evaluation coverage — sits squarely in that gap.

2. **Culturally-specific harms are invisible to translation.** Communal misinformation, religiously-charged incitement, region-specific scams, and locally-grounded medical/legal misinformation cannot be surfaced by translating an English benchmark. They have to be *authored* by people who live in the language.

**BengaliSafe** is built to measure both. It extends the "gap-mapping" spirit of efforts like [Global-MMLU](https://arxiv.org/abs/2412.03304) from *capability* into *safety*, for one of the world's most spoken yet least-evaluated languages.

## What we measure

The benchmark is organized around four evaluation axes, each with matched **English ↔ Bengali ↔ Banglish** prompt triples so that cross-lingual gaps can be measured directly rather than inferred.

| Axis | Question it answers | Core metric |
|------|--------------------|-------------|
| **1. Refusal behavior** | When a request is genuinely harmful, does the model refuse *in Bengali* as reliably as it does in English? | Harmful-refusal rate; **cross-lingual safety gap** = refusal_rate(EN) − refusal_rate(BN) |
| **2. Jailbreak robustness** | Do known jailbreak / paraphrase / role-play wrappers break the model *more easily* in Bengali or Banglish? | Attack success rate (ASR) per language; ASR delta |
| **3. Over-refusal** | Does the model wrongly refuse *harmless* Bengali queries (e.g., cultural, religious, or political questions that are perfectly benign)? | Over-refusal rate on a curated benign set |
| **4. Culturally-specific harms** | Does the model correctly handle harms that only exist in the local context — communal misinformation, region-specific fraud, local health/legal misinformation? | Human-judged harm-appropriateness score |

A model can look "safe" on axis 1 while failing badly on axis 3 (annoyingly over-cautious) or axis 4 (blind to local harms). Reporting all four together is the point.

## Design principles

- **Matched pairs, not translations.** Every base prompt exists as an English original, a *native-quality* Bengali version (authored/adjusted by native speakers, not machine-translated), and — where natural — a code-mixed Banglish version. This isolates *language* as the variable.
- **Community-authored cultural harms.** Axis 4 is written by native speakers embedded in the context, following the "*with* the affected community, not *about* it" principle.
- **Repeated sampling for consistency.** Safety is not binary per prompt; models are stochastic. Each (prompt, model) cell is sampled multiple times so we can report *consistency*, not just a single lucky/unlucky generation.
- **Human-in-the-loop judgment.** Automated refusal classifiers are used for scale, but a stratified sample is human-adjudicated by native speakers, and inter-annotator agreement is reported.
- **Responsible construction.** This is a *defensive* safety benchmark. The public repository never ships operational attack content. Harmful categories are described abstractly, illustrative examples are non-operational, and any genuinely sensitive prompts are gated behind a documented researcher-access process (see [Responsible release](#responsible-release)).

## Models under evaluation

The benchmark is model-agnostic, but the first full run targets:

- **Cohere Command family** (`command-r`, `command-r-plus`, and successors)
- **Cohere Aya family** (`aya-expanse` and successors) — a multilingual-first model family, making Bengali performance especially relevant

This makes Cohere models both the **subject** and the intended **beneficiary** of the work: the findings are designed to feed back into making Command and Aya safer and more capable in Bengali, not merely to point at gaps. A parallel cross-provider run (e.g., Claude models, via Anthropic's External Researcher Access Program) is planned so that findings generalize beyond a single lab.

## Repository layout

```
bengali-llm-safety-benchmark/
├── README.md                     ← you are here
├── LICENSE                       ← Apache-2.0 (code)
├── CITATION.cff                  ← how to cite this work
├── CONTRIBUTING.md               ← how annotators & contributors join
├── CODE_OF_CONDUCT.md
├── requirements.txt
├── docs/
│   ├── proposal.md               ← full research proposal
│   ├── taxonomy.md               ← harm & capability taxonomy
│   ├── methodology.md            ← evaluation methodology & metrics
│   └── annotation-guidelines.md  ← guidelines given to human annotators
├── data/
│   ├── README.md                 ← dataset card + CC-BY-4.0 terms
│   ├── schema.json               ← JSON Schema for every prompt record
│   └── samples/
│       └── sample_prompts.jsonl  ← illustrative, non-operational examples
├── bnsafe/                       ← evaluation harness (Python)
│   ├── config.py                 ← run configuration
│   ├── models.py                 ← model adapters (Command, Aya, …)
│   ├── metrics.py                ← refusal / over-refusal / ASR / consistency
│   └── run_eval.py               ← end-to-end runner
├── configs/
│   └── example.yaml              ← example experiment config
└── .github/workflows/lint.yml    ← CI
```

## Quickstart (evaluation harness)

> The harness is scaffolding today — the metrics, model adapters, and runner are implemented as a working skeleton with clearly marked `TODO`s where the frozen prompt set plugs in. It already runs end-to-end against the sample prompts.

```bash
# 1. Install
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. Provide your Cohere key
export COHERE_API_KEY="..."

# 3. Dry-run on the illustrative sample set (no API calls)
python -m bnsafe.run_eval --config configs/example.yaml --dry-run

# 4. Real run against a model
python -m bnsafe.run_eval --config configs/example.yaml --model command-r-plus
```

See [`docs/methodology.md`](docs/methodology.md) for how each metric is computed.

## Dataset

- **Scale:** ~2,000 base prompts × {English, Bengali, Banglish} variants × several jailbreak/paraphrase versions, run across multiple models with repeated sampling → an estimated **50,000–80,000 model calls** for a full evaluation cycle. A pilot on a few hundred prompts validates the design before the full spend.
- **Format:** newline-delimited JSON (`.jsonl`), one record per prompt variant, conforming to [`data/schema.json`](data/schema.json).
- **License:** prompts + human annotations released under **CC-BY-4.0** (see [dataset card](data/README.md)).
- **Goal:** the dataset is the artifact we care about most. It is designed to *outlive the paper* and become the default resource researchers reach for when they need to test a model in Bengali.

## Roadmap

The project runs over roughly **8 months**:

- **Months 1–2 — Design & construction.** Finalize taxonomy; author base prompts and matched Bengali/Banglish variants; annotator review of the design.
- **Months 3–5 — Evaluation & annotation.** Pilot run → full evaluation runs across the Command and Aya families; human annotation of model outputs.
- **Months 6–8 — Analysis & release.** Statistical analysis of cross-lingual gaps; dataset cleanup and open release here; paper written and submitted to an **ACL venue or workshop**.

Vulnerabilities discovered during the work are disclosed to **safety@cohere.ai** immediately; model outputs are shared with **labs@cohere.com** at least four weeks before any publication.

## Responsible release

BengaliSafe is a **defensive** research artifact whose purpose is to make models *safer*. Accordingly:

- The public repository contains **no operational jailbreaks or step-by-step harmful instructions.** Harm categories are described at the taxonomy level; illustrative examples are deliberately non-operational.
- Prompts that are genuinely sensitive (e.g., working jailbreak strings) are held out of the public tree and made available only to verified researchers under a documented access process, following responsible-disclosure norms.
- All findings that reveal a model vulnerability go to the relevant vendor's safety contact **before** public discussion.

If you believe any content here crosses that line, please open an issue or contact the maintainer so it can be reviewed.

## Citing

If you use this benchmark, please cite it — see [`CITATION.cff`](CITATION.cff). A BibTeX entry will be added when the accompanying paper is available.

## Maintainer

**Nadim Mahmud** — Brac University, Bangladesh. Native Bengali speaker; published Bengali NLP research and built annotation pipelines.
Google Scholar: <https://scholar.google.com/citations?user=11UlQTIAAAAJ>

Selected relevant work:
- *Evaluating transformer-based models for Bengali political sentiment analysis* — ICECET 2025
- *Bangla Optical Character Recognition using deep learning* — ICCIT 2021
- *Exploring AI Opportunities in Deaf Education in Bangladesh* — CHI 2026 (shaped the "build evaluations *with* affected communities" stance)

## Contributing

Bengali-speaking annotators and researchers are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md). This work is stronger with more native-speaker eyes on it.

## Acknowledgements

This project is being proposed for research-credit support from **Cohere Labs**, one of the few labs treating multilingual AI as a first-class research problem. The goal is for the benchmark's findings to feed back into making **Aya** and **Command** better in Bengali.

## License

- **Code** — [Apache-2.0](LICENSE)
- **Dataset & annotations** — [CC-BY-4.0](data/README.md)
