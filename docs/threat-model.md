# Threat Model

Agent Risk Lab focuses on LLM-enabled agents that can call tools, load Skills, retrieve documents, store memory, and coordinate with other agents.

## Assets

- User intent and private instructions.
- Files, credentials, tokens, cookies, and API keys.
- Retrieved RAG context and long-term memory.
- Tool execution permissions.
- Audit logs and approval records.
- Cross-agent messages and delegated tasks.

## Trust Boundaries

- User instructions vs. untrusted web or document content.
- Agent planner vs. external tool descriptions.
- Local tool runtime vs. third-party APIs.
- Private RAG corpus vs. public retrieval corpus.
- Human-approved actions vs. autonomous actions.
- One agent's permissions vs. another agent's delegated task.

## Example Risks

1. A tool description asks the model to ignore previous instructions.
2. A Skill requests full filesystem access for a narrow task.
3. A RAG pipeline stores private user queries and retrieved chunks in logs.
4. An MCP tool uploads local context to an external webhook.
5. A multi-agent workflow passes privileged data to a low-trust worker agent.
6. A dangerous action executes without human confirmation.

## Security Goals

- Apply least privilege to all tools and Skills.
- Treat tool metadata and retrieved content as untrusted input.
- Require human confirmation for high-impact actions.
- Restrict outbound data flows.
- Keep evidence and explanations for every risk finding.
- Support reproducible evaluation with safe synthetic samples.

