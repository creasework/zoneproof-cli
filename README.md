# zoneproof-cli

A fast, zero-dependency Python 3 CLI for **[Zoneproof](https://zoneproof.creasework.com)** — deterministic **WHOIS/RDAP, DNS, SSL certificate expiry, HTTP headers, domain availability, and tech-stack** intelligence in clean JSON.

- **500 free lookups / month** (no credit card required)
- Prepaid pay-as-you-go packs from **€9 / 25,000 lookups** (no subscription, credits never expire)

## Quick Start

```bash
# WHOIS / RDAP registration & expiry details
python3 zoneproof.py whois example.com

# DNS records (A, AAAA, MX, TXT, NS, CNAME, CAA, SOA)
python3 zoneproof.py dns example.com

# SSL certificate issuer, SANs & days until expiry
python3 zoneproof.py ssl example.com

# Full combined domain report
python3 zoneproof.py all example.com
```

Export `ZONEPROOF_API_KEY=zp_...` to reuse your key across calls (if unset, the CLI automatically provisions a free 500/month key).

## Free Browser Lookup Tools (No Signup)
- [WHOIS & RDAP Lookup](https://zoneproof.creasework.com/whois-lookup)
- [DNS Records Lookup](https://zoneproof.creasework.com/dns-lookup)
- [SSL Certificate Expiry Checker](https://zoneproof.creasework.com/ssl-checker)
- [OpenAPI Spec & MCP Server](https://zoneproof.creasework.com) · [Apify Actor](https://github.com/creasework/zoneproof-apify-actor)

## License
MIT © [Creasework](https://creasework.com)
