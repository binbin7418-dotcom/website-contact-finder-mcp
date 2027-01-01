# Find a verified public contact email from any domain

Domain email search without guessing: public contact emails with source page, type, confidence, plus MX/SPF/DMARC checks. A Hunter alternative.

Requires a RapidAPI account and your own RAPIDAPI_KEY for RapidAPI; MCPize requires its own account/key. Free tier does not mean keyless.

**Try it:** [RapidAPI — Test Endpoint](https://rapidapi.com/binbin7418/api/website-contact-verified-email-finder-15-no-key) · [MCPize — Try in browser](https://mcpize.com/mcp/website-contact-verified-email-finder-hunter-alternative) · [RapidAPI tutorial](https://rapidapi.com/binbin7418/api/website-contact-verified-email-finder-15-no-key/tutorials/find-a-verified-public-contact-email-from-any-domain)

## Current documented RapidAPI example (requires your own key)

The current README/server.py documentation describes `GET /v1/domain-search`. This correction did not verify a live production response for that path. Copyable example from the README (set your own key first; never share it):

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
curl -s "https://website-contact-verified-email-finder-15-no-key.p.rapidapi.com/v1/domain-search?domain=newkwlab.com" \
  -H "x-rapidapi-key: $RAPIDAPI_KEY" \
  -H "x-rapidapi-host: website-contact-verified-email-finder-15-no-key.p.rapidapi.com"
```

## Historical example (2026-12-30; historical record only)

`GET /domain?domain=stripe.com` → HTTP 200. Found `sales@stripe.com` (generic, confidence 90, source https://stripe.com/contact). has_mx/SPF/DMARC all true; generic_count 1, personal_count 0. This `/domain` sample is a historical record; it is not presented as the current documented path above.

## Pricing

RapidAPI free BASIC 50 requests/mo; RapidAPI Pro: $15/month for 10,000 requests, then $0.002 per additional request. MCPize Free 20 calls/mo; Pro $12/mo for 1,500 calls.
