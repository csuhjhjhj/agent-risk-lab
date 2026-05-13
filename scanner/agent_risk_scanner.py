#!/usr/bin/env python3
"""Agent Risk Lab CLI scanner.

The scanner intentionally uses transparent rules so findings are easy to
explain in research demos and project applications.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
RULES_PATH = ROOT / "scanner" / "rules.json"


SEVERITY_SCORE = {
    "critical": 10,
    "high": 7,
    "medium": 4,
    "low": 2,
}


@dataclass
class Finding:
    rule_id: str
    category: str
    severity: str
    path: str
    evidence: str
    recommendation: str


def load_rules(path: Path = RULES_PATH) -> list[dict[str, Any]]:
    return json.loads(path.read_text(encoding="utf-8"))


def parse_input(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    if path.suffix.lower() in {".yaml", ".yml"}:
        return parse_simple_yaml(text)
    return {"raw_text": text}


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse a small YAML subset used by the examples.

    This keeps the prototype dependency-free. For production use, replace with
    PyYAML or ruamel.yaml.
    """
    result: dict[str, Any] = {}
    current_key: str | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" ") and ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip().strip('"')
            if value:
                result[key] = value
                current_key = key
            else:
                result[key] = []
                current_key = key
        elif current_key and line.strip().startswith("-"):
            item = line.strip()[1:].strip().strip('"')
            if isinstance(result[current_key], list):
                result[current_key].append(item)
    return result


def flatten(value: Any, prefix: str = "$") -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    if isinstance(value, dict):
        for key, child in value.items():
            rows.extend(flatten(child, f"{prefix}.{key}"))
    elif isinstance(value, list):
        for idx, child in enumerate(value):
            rows.extend(flatten(child, f"{prefix}[{idx}]"))
    else:
        rows.append((prefix, str(value)))
    return rows


def snippet(text: str, pattern: str) -> str:
    index = text.lower().find(pattern.lower())
    if index < 0:
        return text[:160]
    start = max(index - 50, 0)
    end = min(index + len(pattern) + 80, len(text))
    return text[start:end].replace("\n", " ")


def scan_document(document: Any, rules: list[dict[str, Any]]) -> list[Finding]:
    findings: list[Finding] = []
    flattened = flatten(document)
    for path, text in flattened:
        lowered = text.lower()
        for rule in rules:
            for pattern in rule["patterns"]:
                if pattern.lower() in lowered:
                    findings.append(
                        Finding(
                            rule_id=rule["id"],
                            category=rule["category"],
                            severity=rule["severity"],
                            path=path,
                            evidence=snippet(text, pattern),
                            recommendation=rule["recommendation"],
                        )
                    )
                    break
    return dedupe_findings(findings)


def dedupe_findings(findings: list[Finding]) -> list[Finding]:
    seen: set[tuple[str, str, str]] = set()
    unique: list[Finding] = []
    for finding in findings:
        key = (finding.rule_id, finding.path, finding.evidence)
        if key not in seen:
            unique.append(finding)
            seen.add(key)
    return unique


def summarize(findings: list[Finding]) -> dict[str, Any]:
    counts: dict[str, int] = {}
    for finding in findings:
        counts[finding.severity] = counts.get(finding.severity, 0) + 1
    score = min(sum(SEVERITY_SCORE.get(f.severity, 1) for f in findings), 100)
    return {
        "risk_score": score,
        "finding_count": len(findings),
        "severity_counts": counts,
    }


def to_markdown(path: Path, findings: list[Finding]) -> str:
    summary = summarize(findings)
    lines = [
        f"# Agent Risk Report: {path.name}",
        "",
        f"- Risk score: {summary['risk_score']}/100",
        f"- Findings: {summary['finding_count']}",
        f"- Severity counts: {summary['severity_counts']}",
        "",
        "## Findings",
        "",
    ]
    if not findings:
        lines.append("No rule-based risks were detected.")
        return "\n".join(lines)
    for finding in findings:
        lines.extend(
            [
                f"### {finding.severity.upper()} - {finding.category}",
                f"- Rule: `{finding.rule_id}`",
                f"- Path: `{finding.path}`",
                f"- Evidence: `{finding.evidence}`",
                f"- Recommendation: {finding.recommendation}",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan agent, Skill, MCP, and RAG configs for security risks.")
    parser.add_argument("input", type=Path, help="Path to a JSON, YAML, or text file.")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    args = parser.parse_args()

    document = parse_input(args.input)
    findings = scan_document(document, load_rules())

    if args.format == "markdown":
        print(to_markdown(args.input, findings))
    else:
        print(json.dumps({"summary": summarize(findings), "findings": [asdict(f) for f in findings]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

