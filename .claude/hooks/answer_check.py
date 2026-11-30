#!/usr/bin/env python3
"""Stop hook: every reply must show the notice; rule answers need an official link.
Blocks at most once per turn (stop_hook_active), so it can never loop."""
import json, re, sys

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
if data.get("stop_hook_active"):
    sys.exit(0)
msg = data.get("last_assistant_message") or ""
if not msg.strip():
    sys.exit(0)

problems = []
if "AI help only" not in msg:
    problems.append('Add the one-line notice at the top: "⚠️ AI help only — not legal advice. AI can make mistakes. Check every point on the official link yourself. Official rules are re-checked weekly."')

rule_words = re.search(r"\b(eligib\w*|requir\w*|must|minimum|CRS|NOC|TEER|CLB|NCLC|police certificate|proof of funds|fee|deadline)\b", msg, re.I)
has_link = re.search(r"https?://[^\s)]*(canada\.ca|gc\.ca)", msg, re.I)
safe_out = re.search(r"Couldn.t open the official page|Not found on the official site", msg, re.I)
if rule_words and not has_link and not safe_out:
    problems.append("This reply talks about rules but shows no official canada.ca / gc.ca link. Add the quoted rule + link, or say \"Couldn't open the official page today\".")

if problems:
    print("Strict mode check failed:\n- " + "\n- ".join(problems), file=sys.stderr)
    sys.exit(2)
sys.exit(0)
