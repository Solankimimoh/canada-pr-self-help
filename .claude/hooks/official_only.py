#!/usr/bin/env python3
"""PreToolUse hook: allow web reads only from official Government of Canada sites.
No network access, no files written. Exit 2 = block (message goes back to Claude)."""
import json, re, sys
from urllib.parse import urlparse

OFFICIAL = ("canada.ca", "gc.ca")
URL_RE = re.compile(r"https?://[^\s'\"<>)]+", re.I)

def official(host):
    host = (host or "").lower().split(":")[0]
    return any(host == d or host.endswith("." + d) for d in OFFICIAL)

def url_ok(url):
    return official(urlparse(url if "://" in url else "https://" + url).hostname)

def block(msg):
    print("Blocked by strict mode: " + msg, file=sys.stderr)
    sys.exit(2)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
tool = data.get("tool_name", "")
inp = data.get("tool_input", {}) or {}

if tool == "WebSearch":
    allowed = inp.get("allowed_domains") or []
    if not allowed or not all(official(d) for d in allowed):
        block('WebSearch must set allowed_domains to official sites only, e.g. ["canada.ca", "gc.ca"].')
    sys.exit(0)

if tool == "Bash":
    # shortcut: only checks URLs written in the command; a URL built at runtime would pass — upgrade to a network sandbox if that matters.
    bad = [u for u in URL_RE.findall(inp.get("command", "")) if not url_ok(u)]
    if bad:
        block(f"{bad[0]} is not an official Government of Canada site (canada.ca / gc.ca).")
    sys.exit(0)

url = inp.get("url") or inp.get("uri") or ""
if url:
    if not url_ok(url):
        block(f"{url} is not an official Government of Canada site (canada.ca / gc.ca). Use the path map.")
    sys.exit(0)

# Other web tools (MCP search/scrape/browse) with no URL to check: we can't confirm the source is official.
if tool.startswith("mcp__"):
    block(f"{tool} has no official URL to check. Use WebFetch on a canada.ca / gc.ca page from the path map, or WebSearch with allowed_domains.")
sys.exit(0)
