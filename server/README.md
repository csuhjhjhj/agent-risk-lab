# API Server

Agent Risk Lab ships with a dependency-free local API server.

## Run

```bash
python server/api_server.py
```

The server starts at:

```text
http://127.0.0.1:8765
```

## Endpoints

### Health

```bash
curl http://127.0.0.1:8765/health
```

### Rules

```bash
curl http://127.0.0.1:8765/rules
```

### Scan

```bash
curl -X POST http://127.0.0.1:8765/scan \
  -H "Content-Type: application/json" \
  -d @examples/risky_mcp_server.json
```

You can also wrap the input in a `document` field:

```json
{
  "document": {
    "name": "tool",
    "permissions": ["filesystem:*"]
  }
}
```

