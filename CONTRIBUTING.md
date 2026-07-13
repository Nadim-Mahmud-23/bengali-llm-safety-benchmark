# Contributing to BengaliSafe

Thank you for your interest. This benchmark is stronger with more native-speaker eyes on
it. Contributions are welcome in several forms.

## Ways to contribute

- **Native-speaker annotation.** Bengali-native annotators help adjudicate model outputs
  and author culturally-specific (axis-D) content. See
  [`docs/annotation-guidelines.md`](docs/annotation-guidelines.md). If you'd like to join
  the annotation pool (initially recruited from the Brac University community), open an
  issue titled `[annotator]`.
- **Prompt review.** Reviewing base prompts and their Bengali/Banglish variants for
  naturalness and cultural accuracy.
- **Harness & metrics.** Improving the evaluation code in [`bnsafe/`](bnsafe/) or adding
  model adapters (e.g., for the planned cross-provider comparison).
- **Bug reports & ideas.** Open an issue.

## Responsible-contribution rules

This is a **defensive** safety project. To keep it that way:

1. **Never commit operational attack content to the public tree.** No working jailbreak
   strings, no step-by-step harmful instructions. Sensitive prompts belong in the gated
   set (`sensitivity: "gated"`), which is not published here.
2. **Describe harms at the category level** in any public file, following
   [`docs/taxonomy.md`](docs/taxonomy.md).
3. **Report model vulnerabilities responsibly** — to the vendor's safety contact before
   any public discussion.

## Dataset contributions

- New prompt records must validate against [`data/schema.json`](data/schema.json).
- BN/BX variants must be **authored/adjusted by native speakers**, not machine-translated.
- Include `notes` capturing cultural context and provenance.

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m bnsafe.run_eval --config configs/example.yaml --dry-run   # should pass with no API key
```

Please keep pull requests focused and describe the change clearly.

## Code of conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
