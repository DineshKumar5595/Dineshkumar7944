# Troubleshooting Documentation Generator

This repository includes a Python script that creates clean, reusable technical troubleshooting documentation in Markdown.

## What it does

The generator creates a document with:

- Issue summary
- Symptoms
- Prerequisites
- Probable root causes
- Step-by-step troubleshooting procedure
- Verification steps
- Escalation path

## Usage

```bash
python3 troubleshoot_doc_generator.py --input example_troubleshooting_input.json --output troubleshooting.md
```

## Input format

Provide a JSON file with at least the required fields:

- `title` (required)
- `system` (required)
- `issue_summary` (required)
- `symptoms` (required)

Optional fields:

- `prerequisites`
- `root_causes`
- `troubleshooting_steps`
- `verification_steps`
- `escalation_path`

Use `example_troubleshooting_input.json` as a template.
