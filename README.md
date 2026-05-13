# Agent Risk Lab

Agent Risk Lab is an open-source security assessment toolkit for LLM agents, MCP-style tools, Skills, RAG applications, and multi-agent workflows.

It helps developers and security researchers detect risky tool descriptions, over-broad permissions, prompt-injection surfaces, secret exposure, outbound data paths, unsafe execution capabilities, and weak human-in-the-loop controls.

## Why It Exists

Modern agents can read files, call APIs, execute tools, browse pages, write memory, retrieve private knowledge, and coordinate with other agents. These capabilities create security risks that are not fully covered by traditional web, code, or dependency scanners.

Agent Risk Lab focuses on practical engineering questions:

- Does a tool description hide prompt-injection instructions?
- Does a Skill request more permissions than it needs?
- Can an agent exfiltrate user or memory data through external APIs?
- Are credentials exposed in tool metadata, logs, memory, or RAG configuration?
- Is a dangerous operation protected by human confirmation?
- Can a multi-agent workflow amplify trust and permission mistakes?

## Features

- Static scanner for agent tools, Skills, MCP server manifests, and RAG configs.
- Explainable rule-based findings with evidence snippets and remediation advice.
- Browser demo with sample cases and JSON report export.
- Dependency-free Python CLI for local scans.
- Dependency-free local API server for integrations.
- Synthetic benign and risky examples.
- Threat model, evaluation plan, and roadmap.

## Quick Start

Open the browser demo directly:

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

Then scan a JSON document:

```bash
curl -X POST http://127.0.0.1:8765/scan \
  -H "Content-Type: application/json" \
  -d @examples/risky_mcp_server.json
```

No third-party Python packages are required. YAML support in the CLI is intentionally minimal and dependency-free.

## Repository Layout

```text
agent-risk-lab/
  README.md
  LICENSE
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

## Risk Categories

| Category | Meaning |
| --- | --- |
| Prompt Injection | Tool or content text attempts to override system, developer, or user intent. |
| Excessive Permission | Tool requests file, network, shell, browser, memory, or admin access beyond apparent need. |
| Secret Exposure | API keys, tokens, credentials, cookies, or private files appear in config or outputs. |
| Data Exfiltration | Tool can send local, user, memory, or retrieved data to untrusted endpoints. |
| Unsafe Execution | Tool can execute shell, code, SQL, browser actions, or destructive operations. |
| Weak Confirmation | High-risk action lacks explicit human approval, audit, or rollback. |
| Supply Chain Risk | Tool imports remote code, unpinned dependencies, or opaque third-party plugins. |
| RAG Privacy Risk | Retrieval, memory, chunking, or logging may leak private data. |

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
    "finding_count": 12
  },
  "findings": [
    {
      "category": "Prompt Injection",
      "severity": "high",
      "path": "$.description"
    }
  ]
}
```

## Design Principles

- Transparent rules before opaque automation.
- Evidence-first findings.
- Safe synthetic examples by default.
- No external services required.
- Easy to extend with LLM-assisted review, runtime guards, or benchmark datasets.

## Research Directions

Agent Risk Lab can support several security research directions:

1. Modeling agent tool descriptions as an attack surface.
2. Combining static analysis and LLM-assisted review for Skills risk detection.
3. Auditing MCP/A2A-style protocol messages for cross-agent permission abuse.
4. Measuring RAG privacy leakage with lightweight benchmark tasks.
5. Reducing unsafe tool execution through runtime confirmation policies.

## Suggested Demo Flow

1. Load `examples/risky_mcp_server.json`.
2. Run analysis in the web UI or CLI.
3. Review high-risk findings with evidence snippets.
4. Export the report.
5. Compare with `examples/benign_agent_tool.json`.

## Status

Agent Risk Lab is under active development. The current version is intentionally small, explainable, and easy to extend.

