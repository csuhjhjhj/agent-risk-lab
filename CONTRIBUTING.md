# Contributing

Contributions are welcome.

Good first contributions include:

- adding risky or benign examples,
- improving detection rules,
- documenting agent-specific attack patterns,
- adding evaluation samples,
- improving the browser demo,
- adding adapters for MCP, A2A, ANP, LangChain, AutoGen, or SmolAgents.

## Development

Run the CLI:

```bash
python scanner/agent_risk_scanner.py examples/risky_mcp_server.json
```

Run the API server:

```bash
python server/api_server.py
```

Open the browser demo:

```text
web/index.html
```

## Rule Guidelines

Rules should be:

- explainable,
- easy to test,
- tied to a concrete risk category,
- paired with actionable remediation advice.

Avoid rules that only create vague warnings.

