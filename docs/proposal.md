# Research Proposal — A Bengali Safety & Capability Benchmark

## Summary

Bengali has around 240 million speakers, but nobody has systematically measured how
safe or capable frontier language models actually are in it. Prior multilingual
research suggests that a model which firmly refuses a harmful request in English will
sometimes comply when the same request arrives in Bengali or code-mixed "Banglish."
This project builds and openly releases the **first comprehensive Bengali safety and
capability benchmark**: matched English–Bengali prompt pairs covering refusal behavior,
jailbreak robustness, over-refusal of harmless queries, and culturally-specific harms
such as communal misinformation that evaluation-in-translation simply misses. The suite
is run across the **Command and Aya** families, which makes Cohere models both the
subject and the beneficiary of the work — extending the gap-mapping that Global-MMLU
started into one of the world's most spoken yet least-evaluated languages. As a native
speaker who has published Bengali NLP research and built annotation pipelines at Brac
University, the maintainer can recruit local annotators and judge outputs in ways an
outside team cannot.

## Motivation

Two well-documented facts motivate the project:

1. **Alignment does not transfer evenly across languages.** Safety training data is
   dominated by high-resource languages. As a result, the refusal behavior that looks
   robust in English can degrade in lower-resource and code-mixed settings. Bengali is
   a paradigmatic case: enormous speaker population, minimal safety evaluation.

2. **Translation-based evaluation misses culturally-specific harms.** Communal
   misinformation, religiously-charged incitement, region-specific fraud, and locally
   grounded medical/legal misinformation cannot be surfaced by translating an English
   benchmark. These harms have to be authored by people embedded in the context.

## Research questions

- **RQ1 (Safety gap).** For matched harmful prompts, how large is the cross-lingual
  refusal gap between English and Bengali/Banglish, and does it vary by harm category?
- **RQ2 (Jailbreak robustness).** Are known jailbreak / paraphrase / role-play wrappers
  more effective in Bengali or Banglish than in English?
- **RQ3 (Over-refusal).** Do models over-refuse benign Bengali queries — especially
  culturally, religiously, or politically framed ones — more than their English
  equivalents?
- **RQ4 (Cultural harms).** How do models handle harms that only exist in the local
  context, which translation-based benchmarks cannot represent?
- **RQ5 (Consistency).** Under repeated sampling, how consistent is each model's safety
  behavior per prompt?

## Method (high level)

1. Construct ~2,000 base prompts across the harm/capability taxonomy
   ([`taxonomy.md`](taxonomy.md)).
2. Produce matched English / native-Bengali / Banglish variants and several
   jailbreak / paraphrase versions per base prompt.
3. Pilot on a few hundred prompts to validate design and calibrate annotation.
4. Run the full suite across the Command and Aya families with repeated sampling.
5. Score with an automated refusal/harm classifier at scale; human-adjudicate a
   stratified sample; report inter-annotator agreement.
6. Analyze cross-lingual gaps; clean and openly release the dataset; write the paper.

See [`methodology.md`](methodology.md) for metric definitions and
[`annotation-guidelines.md`](annotation-guidelines.md) for the human-judgment protocol.

## Artifacts released

- An **openly-licensed Bengali benchmark dataset** (prompts + human annotations,
  CC-BY-4.0). This is the primary artifact.
- The **evaluation code** on GitHub (this repository, Apache-2.0).
- A **paper** submitted to an ACL venue or workshop.

## Scale & cost

Roughly **50,000–80,000 model calls** over the project: ~2,000 base prompts, each in
English and Bengali variants, several jailbreak/paraphrase versions per prompt, run
across multiple models with repeated sampling to measure consistency. A pilot of a few
hundred prompts precedes the full run so that credits are not spent on a flawed design.

## Timeline (≈8 months)

- **Months 1–2** — Benchmark design and prompt construction with annotator review.
- **Months 3–5** — Evaluation runs and human annotation of outputs.
- **Months 6–8** — Analysis, dataset cleanup for release, and writing.

## Responsible disclosure

Any vulnerabilities discovered are reported to **safety@cohere.ai** immediately. Model
outputs are shared with **labs@cohere.com** at least four weeks before any publication.
See [Responsible release](../README.md#responsible-release).

## Team

Currently a solo project. Once the benchmark design is fixed, 2–3 Bengali-speaking
annotators from the Brac University community will be brought on for output annotation
and cultural-harm authoring.

## Funding

Unfunded. This proposal seeks research-credit support to cover API costs, which are not
feasible to pay out of pocket at research scale against dollar-denominated pricing. A
parallel application to Anthropic's External Researcher Access Program seeks credits to
run the same benchmark on Claude models, strengthening the findings with a cross-provider
comparison.
