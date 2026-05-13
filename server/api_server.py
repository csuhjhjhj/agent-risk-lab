#!/usr/bin/env python3
"""Minimal Agent Risk Lab API server.

The server uses only Python's standard library so the project can run anywhere
without dependency setup. It exposes a small JSON API around the same scanner
logic used by the CLI.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from sys import path as sys_path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
sys_path.insert(0, str(ROOT / "scanner"))

from agent_risk_scanner import load_rules, scan_document, summarize  # noqa: E402


RULES = load_rules()


class AgentRiskHandler(BaseHTTPRequestHandler):
    server_version = "AgentRiskLab/0.1"

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_cors_headers()
        self.end_headers()

    def do_GET(self) -> None:
        route = urlparse(self.path).path
        if route == "/health":
            self.write_json({"status": "ok", "service": "agent-risk-lab"})
            return
        if route == "/rules":
            self.write_json({"rules": RULES})
            return
        self.write_json({"error": "not found"}, status=404)

    def do_POST(self) -> None:
        route = urlparse(self.path).path
        if route != "/scan":
            self.write_json({"error": "not found"}, status=404)
            return

        try:
            length = int(self.headers.get("content-length", "0"))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            document = payload.get("document", payload)
            findings = scan_document(document, RULES)
            self.write_json(
                {
                    "summary": summarize(findings),
                    "findings": [asdict(finding) for finding in findings],
                }
            )
        except json.JSONDecodeError:
            self.write_json({"error": "invalid json"}, status=400)
        except Exception as exc:  # pragma: no cover - defensive for demo server
            self.write_json({"error": str(exc)}, status=500)

    def write_json(self, payload: dict, status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_cors_headers()
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_cors_headers(self) -> None:
        self.send_header("access-control-allow-origin", "*")
        self.send_header("access-control-allow-methods", "GET, POST, OPTIONS")
        self.send_header("access-control-allow-headers", "content-type")

    def log_message(self, format: str, *args) -> None:
        print("%s - %s" % (self.address_string(), format % args))


def main() -> int:
    host = "127.0.0.1"
    port = 8765
    server = ThreadingHTTPServer((host, port), AgentRiskHandler)
    print(f"Agent Risk Lab API running at http://{host}:{port}")
    print("Endpoints: GET /health, GET /rules, POST /scan")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

