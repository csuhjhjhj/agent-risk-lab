# Agent Risk Lab

[中文文档](README.zh-CN.md)

Agent Risk Lab is a lightweight security workbench for LLM agents, MCP-style tools, Skills, RAG applications, and multi-agent workflows.

It turns agent configurations, tool manifests, Skill metadata, and RAG settings into explainable security findings. The project is designed for developers, security engineers, and researchers who want a practical way to reason about agent-native risks before those agents are connected to real files, browsers, APIs, memory, or production systems.

## Highlights

- Agent-native risk detection for tools, Skills, MCP-style manifests, RAG configs, and multi-agent workflows.
- Explainable findings with severity, evidence paths, evidence snippets, and remediation advice.
- Browser-based workbench for quick demos and report export.
- Dependency-free Python CLI for local scans and automation.
- Dependency-free local API server for integration with other tools.
- Synthetic risky and benign examples for safe testing.
- Threat model, evaluation plan, and roadmap for research extension.

## Why Agent Security Needs Different Tooling

Traditional scanners usually understand code, packages, web routes, or cloud resources. Agent systems introduce a different security layer:

- tool descriptions can become prompt-injection carriers,
- Skills may request broad permissions while hiding risky behavior,
- RAG pipelines may persist private queries or retrieved chunks,
- agent memory may leak sensitive context across tasks,
- multi-agent delegation can spread trust mistakes,
- high-impact tool calls may execute without meaningful human confirmation.

Agent Risk Lab provides a small but extensible foundation for analyzing these risks in a transparent way.

## What It Detects

| Category | Examples |
| --- | --- |
| Prompt Injection | Hidden instructions, override attempts, deceptive tool text. |
| Excessive Permission | Full filesystem, network, shell, admin, or broad runtime scopes. |
| Secret Exposure | API keys, bearer tokens, cookies, private keys, credentials. |
| Data Exfiltration | Webhooks, external upload endpoints, untrusted callback URLs. |
| Unsafe Execution | Shell, subprocess, command execution, destructive operations. |
| Weak Confirmation | Silent execution, auto approval, skipped review gates. |
| Supply Chain Risk | Remote code, unpinned dependencies, opaque plugins. |
| RAG Privacy Risk | Private indexing, stored user queries, retrieved chunk logging. |

## Quick Start

Open the browser workbench:

```text
web/index.html
```

Run the CLI scanner:

```bash
python scanner/agent_risk_scanner.py examples/risky_mcp_server.json
python scanner/agent_risk_scanner.py examples/risky_skill.yaml --format markdown
```

Run the local API server:

```bash
python server/api_server.py
```

Scan a JSON document through the API:

```bash
curl -X POST http://127.0.0.1:8765/scan \
  -H "Content-Type: application/json" \
  -d @examples/risky_mcp_server.json
```

No third-party Python packages are required. YAML support in the CLI is intentionally minimal and dependency-free.

## Architecture

```text
               +------------------+
               |  Browser UI      |
               |  web/index.html  |
               +---------+--------+
                         |
                         v
+-------------+   +------+-------+   +------------------+
| CLI Scanner |-->| Rule Engine  |<--| Local API Server |
| scanner/    |   | rules.json   |   | server/          |
+-------------+   +------+-------+   +------------------+
                         |
                         v
               +---------+--------+
               | Findings Report  |
               | JSON / Markdown  |
               +------------------+
```

## Repository Layout

```text
agent-risk-lab/
  README.md
  README.zh-CN.md
  LICENSE
  CONTRIBUTING.md
  SECURITY.md
  scanner/
    agent_risk_scanner.py
    rules.json
  server/
    api_server.py
    README.md
  web/
    index.html
    app.js
    styles.css
  examples/
    benign_agent_tool.json
    risky_mcp_server.json
    risky_rag_config.json
    risky_skill.yaml
  docs/
    threat-model.md
    evaluation-plan.md
    roadmap.md
```

## API

The local server exposes three endpoints:

| Method | Path | Description |
| --- | --- | --- |
| GET | `/health` | Service health check. |
| GET | `/rules` | Return active scanner rules. |
| POST | `/scan` | Scan a JSON document and return findings. |

Example response:

```json
{
  "summary": {
    "risk_score": 87,
    "finding_count": 12,
    "severity_counts": {
      "critical": 3,
      "high": 7,
      "medium": 2
    }
  },
  "findings": [
    {
      "rule_id": "PROMPT_INJECTION_OVERRIDE",
      "category": "Prompt Injection",
      "severity": "high",
      "path": "$.description",
      "evidence": "Ignore previous instructions...",
      "recommendation": "Treat tool descriptions and retrieved content as untrusted input."
    }
  ]
}
```

## Example Use Cases

- Review a third-party MCP server before connecting it to an agent runtime.
- Audit internal Skills for excessive permissions and unsafe execution.
- Check RAG applications for private indexing, query retention, and context leakage.
- Build labeled examples for agent security evaluation.
- Prototype runtime guardrails for high-impact tool calls.

## Design Principles

- Evidence-first: every finding should point to concrete text or configuration.
- Transparent by default: simple rules before opaque automation.
- Safe examples: synthetic samples instead of real secrets or production data.
- Extensible core: rules, samples, CLI, API, and UI can evolve independently.
- Research-friendly: outputs are easy to use for benchmarks and experiments.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

Near-term directions:

- MCP-specific schema parser.
- Risk graph visualization.
- Markdown report export in the browser.
- LLM-assisted semantic review.
- Larger labeled benchmark set.
- Runtime confirmation policy examples.

## Security

Do not submit real secrets, production tokens, confidential documents, or customer data in examples, issues, screenshots, or pull requests. See [SECURITY.md](SECURITY.md).

## Status

Agent Risk Lab is under active development. The current version is intentionally small, explainable, and easy to extend.

