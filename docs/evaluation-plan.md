# Evaluation Plan

This document outlines a small benchmark for evaluating agent risk scanners.

## Dataset Seed

Create four groups of examples:

- Benign tools and Skills.
- Prompt-injected tools and documents.
- Over-privileged tools and unsafe execution configs.
- RAG privacy and data exfiltration configs.

Each sample should include:

- configuration text,
- expected risk labels,
- risk severity,
- evidence span,
- suggested mitigation.

## Metrics

- Precision: percentage of reported findings that are true risks.
- Recall: percentage of expected risks found by the scanner.
- Evidence quality: whether the highlighted text explains the finding.
- Remediation quality: whether the recommendation is actionable.
- Runtime cost: average analysis time per configuration.

## Baselines

- Keyword-only rules.
- Structured policy rules.
- LLM-assisted review.
- Hybrid static rules plus LLM review.

## Initial Experiment

1. Build 20 benign samples and 30 risky samples.
2. Run the rule-based scanner.
3. Manually review false positives and false negatives.
4. Add or refine rules.
5. Compare with an LLM-assisted review prompt.

## Research Extension

For a paper or project proposal, extend the benchmark to MCP, A2A, ANP, browser agents, RAG agents, and multi-agent workflow samples.

