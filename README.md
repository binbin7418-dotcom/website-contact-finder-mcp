# Website Contact & Verified Email Finder MCP Server

**Hunter.io ($49/mo) alternative for Claude Desktop, Cursor, Windsurf, and n8n** — Free 50/mo tier, RapidAPI Pro: $15/month for 10,000 requests, then $0.002 per additional request, misses are not billed.

- **RapidAPI**: [Website Contact & Verified Email Finder](https://rapidapi.com/binbin7418/api/website-contact-verified-email-finder-15-no-key?utm_source=github&utm_medium=mcp)
- **n8n Google Sheets Template**: [10-Contact-Finder.json](https://github.com/binbin7418-dotcom/n8n-workflows-newkwlab/blob/main/workflows/10-Contact-Finder.json?utm_source=github&utm_medium=mcp)
- **Bulk Email List Verification**: [EmailCheck API](https://rapidapi.com/binbin7418/api/emailcheck-email-validation-api?utm_source=github&utm_medium=mcp)

## 3-Minute Quickstart (Claude Desktop / Cursor)

```bash
pip install -r requirements.txt
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
```

Add to your `claude_desktop_config.json` or `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "website-contact-finder": {
      "command": "python",
      "args": ["/absolute/path/to/website-contact-finder-mcp/server.py"],
      "env": {
        "RAPIDAPI_KEY": "YOUR_RAPIDAPI_KEY"
      }
    }
  }
}
```

## Direct cURL Test

```bash
curl -s "https://website-contact-verified-email-finder-15-no-key.p.rapidapi.com/v1/domain-search?domain=newkwlab.com" \
  -H "x-rapidapi-key: $RAPIDAPI_KEY" \
  -H "x-rapidapi-host: website-contact-verified-email-finder-15-no-key.p.rapidapi.com"
```
