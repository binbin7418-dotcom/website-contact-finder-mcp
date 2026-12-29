"""Minimal stdio MCP server wrapping NewKwLab Website Contact & Verified Email Finder on RapidAPI."""

import json
import os
import sys
import urllib.parse
import urllib.request

HOST = "website-contact-verified-email-finder-15-no-key.p.rapidapi.com"


def call_rapidapi(path: str, params: dict) -> dict:
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        return {"error": "Set RAPIDAPI_KEY environment variable."}
    qs = urllib.parse.urlencode({k: v for k, v in params.items() if v})
    url = f"https://{HOST}{path}?{qs}"
    req = urllib.request.Request(url, headers={"x-rapidapi-key": key, "x-rapidapi-host": HOST})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


TOOLS = [
    {
        "name": "domain_search",
        "description": "Extract MX-verified emails, phones, and social links from a company domain.",
        "inputSchema": {
            "type": "object",
            "properties": {"domain": {"type": "string"}},
            "required": ["domain"],
        },
    },
    {
        "name": "email_finder",
        "description": "Find and MX-verify a person's B2B email from first_name, last_name, and domain.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "first_name": {"type": "string"},
                "last_name": {"type": "string"},
                "domain": {"type": "string"},
            },
            "required": ["first_name", "last_name", "domain"],
        },
    },
]


def handle_rpc(msg: dict) -> dict | None:
    mid = msg.get("id")
    method = msg.get("method")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "website-contact-finder-mcp", "version": "1.0.0"}}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        p = msg.get("params") or {}
        name = p.get("name")
        args = p.get("arguments") or {}
        if name == "domain_search":
            data = call_rapidapi("/v1/domain-search", {"domain": args.get("domain", "")})
        elif name == "email_finder":
            data = call_rapidapi("/v1/email-finder", args)
        else:
            data = {"error": f"Unknown tool: {name}"}
        return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False, indent=2)}]}}
    if mid is not None:
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    return None


if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        reply = handle_rpc(json.loads(line))
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
