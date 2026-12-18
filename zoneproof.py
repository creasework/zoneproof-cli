#!/usr/bin/env python3
"""Zero-dependency CLI for Zoneproof: WHOIS/RDAP, DNS records, SSL certificate expiry, HTTP headers & tech-stack JSON."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://zoneproof.creasework.com"


def get_free_key():
    req = urllib.request.Request(f"{BASE}/v1/keys/free", method="POST", data=b"{}", headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
        return data.get("api_key") or data.get("key")


def call(api_key, cmd, target):
    dom = target.replace("https://", "").replace("http://", "").split("/")[0]
    url_param = target if target.startswith(("http://", "https://")) else f"https://{dom}"
    if cmd in ("whois", "dns", "ssl", "availability"):
        url = f"{BASE}/v1/{cmd}/{urllib.parse.quote(dom)}"
    elif cmd in ("headers", "tech"):
        url = f"{BASE}/v1/{cmd}?url={urllib.parse.quote(url_param)}"
    else:
        raise ValueError(cmd)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Zoneproof API error {e.code}: {e.read().decode('utf-8', errors='replace')[:300]}")


def main():
    ap = argparse.ArgumentParser(description="Query WHOIS/RDAP, DNS, SSL, HTTP headers & tech stack via Zoneproof.")
    ap.add_argument("command", choices=["whois", "dns", "ssl", "availability", "headers", "tech"], help="Lookup type")
    ap.add_argument("target", help="Domain name or URL (e.g. example.com)")
    ap.add_argument("--key", default=os.environ.get("ZONEPROOF_API_KEY", ""), help="Zoneproof API key (auto-creates a 500/mo free key if omitted)")
    args = ap.parse_args()

    key = args.key or get_free_key()
    if not args.key:
        print(f"# Free Zoneproof key (500 credits/month): {key}", file=sys.stderr)
    res = call(key, args.command, args.target)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
