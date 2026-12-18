# zoneproof-cli

A fast, zero-dependency Python 3 CLI for **[Zoneproof](https://zoneproof.creasework.com)** — deterministic **WHOIS/RDAP, DNS, SSL certificate expiry, HTTP security headers, domain availability, and tech-stack** intelligence in clean JSON.

- **500 free lookups / month** (no signup, no credit card)
- Prepaid pay-as-you-go packs from **€9 / 25,000 lookups** (no subscription, credits never expire)

## Quick Start

```bash
# WHOIS / RDAP registration & expiry details
python3 zoneproof.py whois example.com

# DNS records (A, AAAA, MX, TXT, NS, CNAME, CAA, SOA)
python3 zoneproof.py dns example.com

# SSL certificate issuer, SANs & days until expiry
python3 zoneproof.py ssl example.com

# HTTP security headers grade (A+ to F) & redirect chain
python3 zoneproof.py headers example.com

# Website technology stack detection
python3 zoneproof.py tech example.com

# Domain availability check
python3 zoneproof.py availability example.com
```

Export `ZONEPROOF_API_KEY=zp_...` to reuse your key across calls (if unset, the CLI automatically provisions a free 500/month key).

## Free Browser Lookup Tools (No Signup)
- [WHOIS & RDAP Lookup](https://zoneproof.creasework.com/whois-lookup)
- [DNS Records Lookup](https://zoneproof.creasework.com/dns-lookup)
- [SSL Certificate Expiry Checker](https://zoneproof.creasework.com/ssl-checker)
- [Domain Availability Checker](https://zoneproof.creasework.com/domain-availability) · [Domain Age Checker](https://zoneproof.creasework.com/domain-age-checker) · [HTTP Security Headers](https://zoneproof.creasework.com/http-headers)
- [OpenAPI 3.1 Spec](https://zoneproof.creasework.com/openapi.json) · [Docs](https://zoneproof.creasework.com/docs) · [Apify Actor](https://github.com/creasework/zoneproof-apify-actor)

## License
MIT © [Creasework](https://creasework.com)
