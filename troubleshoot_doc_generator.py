#!/usr/bin/env python3
"""Generate technical troubleshooting documentation from structured input."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import List


@dataclass
class TroubleshootingDoc:
    title: str
    system: str
    issue_summary: str
    symptoms: List[str]
    prerequisites: List[str] = field(default_factory=list)
    root_causes: List[str] = field(default_factory=list)
    troubleshooting_steps: List[str] = field(default_factory=list)
    verification_steps: List[str] = field(default_factory=list)
    escalation_path: List[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

        def bullet(items: List[str]) -> str:
            return "\n".join(f"- {item}" for item in items) if items else "- _None provided_"

        return f"""# {self.title}

## Document metadata
- Generated: {generated_at}
- System/Service: {self.system}

## Issue summary
{self.issue_summary}

## Symptoms
{bullet(self.symptoms)}

## Prerequisites
{bullet(self.prerequisites)}

## Probable root causes
{bullet(self.root_causes)}

## Troubleshooting procedure
{chr(10).join(f'{i + 1}. {step}' for i, step in enumerate(self.troubleshooting_steps)) if self.troubleshooting_steps else '1. _No troubleshooting steps provided_'}

## Verification
{chr(10).join(f'{i + 1}. {step}' for i, step in enumerate(self.verification_steps)) if self.verification_steps else '1. _No verification steps provided_'}

## Escalation path
{bullet(self.escalation_path)}
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a technical troubleshooting documentation markdown file."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to JSON file containing troubleshooting data.",
    )
    parser.add_argument(
        "--output",
        default="troubleshooting.md",
        help="Destination markdown file path (default: troubleshooting.md).",
    )
    return parser.parse_args()


def load_doc(path: Path) -> TroubleshootingDoc:
    payload = json.loads(path.read_text(encoding="utf-8"))
    required = ["title", "system", "issue_summary", "symptoms"]
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError(f"Missing required fields in input JSON: {', '.join(missing)}")
    return TroubleshootingDoc(**payload)


def main() -> None:
    args = parse_args()
    doc = load_doc(Path(args.input))
    output = Path(args.output)
    output.write_text(doc.to_markdown(), encoding="utf-8")
    print(f"Troubleshooting document generated: {output}")


if __name__ == "__main__":
    main()
