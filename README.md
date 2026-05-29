# Prompt Evaluation Lab

Entry-level AI product project for testing prompt quality before shipping AI features.

## What it does

- Loads prompt test cases from JSONL.
- Scores outputs using rubric checks.
- Flags unsafe, vague, or incomplete answers.
- Produces a compact Markdown evaluation report.

## Quick start

```bash
python3 -m src.cli examples/prompt_cases.jsonl
```

## Why it matters

Prompt evaluation is useful for AI product teams because it turns subjective output quality into a repeatable checklist.

## Tests

```bash
PYTHONPATH=. pytest -q
```

