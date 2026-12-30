# Find a verified public contact email from any domain

Domain email search without guessing: public contact emails with source page, type, confidence, plus MX/SPF/DMARC checks. A Hunter alternative with no extra API key setup.

**Try it:** [RapidAPI — Test Endpoint](https://rapidapi.com/binbin7418/api/website-contact-verified-email-finder-15-no-key) · [MCPize — Try in browser](https://mcpize.com/mcp/website-contact-verified-email-finder-hunter-alternative) · [RapidAPI tutorial](https://rapidapi.com/binbin7418/api/website-contact-verified-email-finder-15-no-key/tutorials/find-a-verified-public-contact-email-from-any-domain)

## Real example (2026-12-30)
`GET /domain?domain=stripe.com` → HTTP 200. Found `sales@stripe.com` (generic, confidence 90, source https://stripe.com/contact). has_mx/SPF/DMARC all true; generic_count 1, personal_count 0.

## Pricing
RapidAPI free BASIC 50 requests/mo; RapidAPI Pro: $15/month for 10,000 requests, then $0.002 per additional request. MCPize Free 20 calls/mo; Pro $12/mo for 1,500 calls.
