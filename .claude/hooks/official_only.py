#!/usr/bin/env python3
"""PreToolUse hook: allow web reads only from official Government of Canada sites.
No network access, no files written. Exit 2 = block (message goes back to Claude)."""
import json, sys
from urllib.parse import urlparse

OFFICIAL = ("canada.ca", "gc.ca")

def official(host):
    host = (host or "").lower().split(":")[0]
    return any(host == d or host.endswith("." + d) for d in OFFICIAL)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
tool = data.get("tool_name", "")
inp = data.get("tool_input", {}) or {}

if tool == "WebSearch":
    allowed = inp.get("allowed_domains") or []
    if not allowed or not all(official(d) for d in allowed):
        print('Blocked by strict mode: WebSearch must set allowed_domains to official sites only, e.g. ["canada.ca", "gc.ca"].', file=sys.stderr)
        sys.exit(2)
    sys.exit(0)

url = inp.get("url") or inp.get("uri") or ""
if url and not official(urlparse(url if "://" in url else "https://" + url).hostname):
    print(f"Blocked by strict mode: {url} is not an official Government of Canada site (canada.ca / gc.ca). Use the path map.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
