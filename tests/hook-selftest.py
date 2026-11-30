#!/usr/bin/env python3
"""Self-test for the strict-mode hooks. Run: python3 tests/hook-selftest.py (no network)."""
import json, os, subprocess, sys

HOOKS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".claude", "hooks")

def run(hook, payload):
    data = payload if isinstance(payload, str) else json.dumps(payload)
    return subprocess.run([sys.executable, os.path.join(HOOKS, hook)], input=data, text=True, capture_output=True).returncode

def fetch(url): return {"tool_name": "WebFetch", "tool_input": {"url": url}}
def bash(cmd): return {"tool_name": "Bash", "tool_input": {"command": cmd}}
NOTICE = "⚠️ AI help only — not legal advice."

CASES = [
    ("official_only.py", fetch("https://www.canada.ca/en/x"), 0, "WebFetch canada.ca"),
    ("official_only.py", fetch("https://noc.esdc.gc.ca"), 0, "WebFetch gc.ca subdomain"),
    ("official_only.py", fetch("https://fakecanada.ca/x"), 2, "look-alike domain"),
    ("official_only.py", fetch("https://canada.ca.evil.com/x"), 2, "canada.ca as a subdomain of another site"),
    ("official_only.py", {"tool_name": "mcp__firecrawl__firecrawl_search", "tool_input": {"query": "CEC reddit"}}, 2, "MCP search with no URL"),
    ("official_only.py", {"tool_name": "mcp__firecrawl__firecrawl_scrape", "tool_input": {"url": "https://www.canada.ca/x"}}, 0, "MCP scrape canada.ca"),
    ("official_only.py", {"tool_name": "mcp__Claude_Browser__navigate", "tool_input": {"url": "https://reddit.com"}}, 2, "browser to non-official site"),
    ("official_only.py", bash("curl -s https://immigration-blog.com/cec"), 2, "curl to a blog"),
    ("official_only.py", bash("curl -s https://www.canada.ca/en.html"), 0, "curl to canada.ca"),
    ("official_only.py", bash("mv my-case/00-inbox/a.pdf my-case/05-work/"), 0, "plain shell command"),
    ("official_only.py", {"tool_name": "WebSearch", "tool_input": {"query": "x"}}, 2, "WebSearch without allowed_domains"),
    ("official_only.py", {"tool_name": "WebSearch", "tool_input": {"query": "x", "allowed_domains": ["canada.ca", "gc.ca"]}}, 0, "WebSearch official only"),
    ("answer_check.py", {"last_assistant_message": "You must have CLB 7."}, 2, "rule reply without notice or link"),
    ("answer_check.py", {"last_assistant_message": NOTICE + " You must have CLB 7. https://www.canada.ca/x"}, 0, "good rule reply"),
    ("answer_check.py", {"last_assistant_message": NOTICE + " You must have CLB 7. Couldn't open the official page today."}, 0, "safe fail-out"),
    ("answer_check.py", {"stop_hook_active": True, "last_assistant_message": "x"}, 0, "loop guard"),
]

fails = 0
for hook, payload, want, name in CASES:
    got = run(hook, payload)
    ok = got == want
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {hook:18} want={want} got={got}  {name}")
print(f"\n{len(CASES) - fails}/{len(CASES)} passed")
sys.exit(1 if fails else 0)
