#!/usr/bin/env python3
"""Self-test for the strict-mode hooks. Run: python3 tests/hook-selftest.py (no network)."""
import json, os, subprocess, sys, tempfile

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
    ("official_only.py", bash("mv my-case/00-inbox/a.pdf my-case/02-documents/"), 0, "plain shell command"),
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

# session_start.py + check_folder.py: a tidy folder gives no reminder; every misplaced file is named; nothing is moved
M = "02-documents/Main-applicant/"
TIDY = {"README.md": "guide", "00-inbox/IMG_1.zip": "new", "01-case-file/status.md": "# Case status", "01-case-file/drafts/Request_draft.md": "d",
        M + "Passport/Chen-Mei-Passport-2024-05-10.pdf": "p", M + "Police-India/Chen-Mei-Police-certificate-India-2026-10-02.pdf": "pc",
        M + "Work-New-Scan-Ltd/Chen-Mei-Reference-letter-New-Horizons-2026-11-20.pdf": "letter",
        M + "Work-Northwind/Pay-stubs/Chen-Mei-Pay-stub-Northwind-2026-10-01.pdf": "stub 1", M + "Work-Northwind/Pay-stubs/Chen-Mei-Pay-stub-Northwind-2026-10-15.pdf": "stub 2",
        "02-documents/Spouse/Other-documents/Rao-Arjun-Work-permit-2025.pdf": "wp", "02-documents/Child-1-Asha/Photo/Rao-Asha-Photo-2026-12-01.jpg": "ph",
        "03-upload-ready/Chen-Mei-Passport-1.pdf": "p", "03-upload-ready/Chen-Mei-Proof-of-work-Northwind-1.pdf": "joined",
        "04-ircc-letters/2027-02-03-Invitation-to-apply.pdf": "ita", "99-archive/any name (1).zip": "z"}
MESS = {"backup/a.pdf": "not one of the 6", "02-documents/loose.pdf": "not in a person", M + "loose.pdf": "not in a person", M + "Misc/Chen-Mei-Letter-2026.pdf": "not in a person",
        M + "Passport/Chen-Mei-Passport-copy.pdf": "file name", M + "Passport/PA_Passport_2026.pdf": "file name", M + "Passport/Chen-M\u00e9i-Passport.pdf": "file name",
        M + "Work-Northwind/hours-note.md": "file name", M + "Work-Northwind/stubs.zip": "file name", M + "Work-Northwind/Pay-stubs/Chen-Mei-Pay-stub-Northwind-2026-10-16.pdf": "same file as",
        "03-upload-ready/Chen-Mei-Passport.pdf": "file name", "03-upload-ready/Chen-Mei-Passport-1.docx": "file name", "03-upload-ready/Chen-Mei-Proof-of-work-Big-2.pdf": "4 MB",
        "03-upload-ready/old/Chen-Mei-Passport-1.pdf": "no folders inside", "04-ircc-letters/letter.pdf": "YYYY-MM-DD", "05-work/PA_Letter.pdf": "older folder layout"}
TEXT = {**{k: v + k for k, v in MESS.items()}, M + "Work-Northwind/Pay-stubs/Chen-Mei-Pay-stub-Northwind-2026-10-16.pdf": "stub 2", "03-upload-ready/Chen-Mei-Proof-of-work-Big-2.pdf": "x" * 4_000_000}
CHECK = os.path.join(HOOKS, "..", "scripts", "check_folder.py")
FOLDERS = [(TIDY, {}, "tidy case folder"), ({**TIDY, **TEXT}, MESS, "messy case folder")]
for files, want, name in FOLDERS:
    with tempfile.TemporaryDirectory() as t:
        for f, text in files.items():
            p = os.path.join(t, "my-case", f)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(text)
        r = subprocess.run([sys.executable, os.path.join(HOOKS, "session_start.py")], env={**os.environ, "CLAUDE_PROJECT_DIR": t}, text=True, capture_output=True)
        left = sum(len(fs) for _, _, fs in os.walk(t))
        c = subprocess.run([sys.executable, CHECK, os.path.join(t, "my-case")], text=True, capture_output=True)
        lines = c.stdout.splitlines()
        missed = [k for k, why in want.items() if not any(l.startswith(k.split("/")[0] if why.startswith(("not one", "older")) else k) and why in l for l in lines)]
        said = f"{len(want)} thing(s) in my-case/" in r.stdout if want else "Tidy" in c.stdout and "thing(s)" not in r.stdout
        ok = r.returncode == 0 and c.returncode == bool(want) and said and not missed and len(lines) == max(1, len(want)) and left == len(files)
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {'session_start.py':18} {name}" + ("" if ok else f"\nmissed: {missed}\n{c.stdout}{c.stderr}{r.stdout}{r.stderr}"))

# file_docs.py: one wrong move stops them all; nothing is overwritten; emptied folders of the older layout go away
FILE = os.path.abspath(os.path.join(HOOKS, "..", "scripts", "file_docs.py"))
P, W = "my-case/" + M + "Passport/Chen-Mei-Passport-2024.pdf", "my-case/" + M + "Work-Northwind/Chen-Mei-T4-Northwind-2025.pdf"
MOVES = [(["my-case/00-inbox/a.pdf", P, "my-case/00-inbox/b.pdf", "my-case/" + M + "T4.pdf"], False, "one wrong place stops all"),
         (["my-case/00-inbox/a.pdf", P, "my-case/00-inbox/b.pdf", P], False, "same new name twice"),
         (["my-case/00-inbox/a.pdf", "my-case/99-archive/taken.pdf"], False, "never overwrites"),
         (["my-case/00-inbox/a.pdf", "a.pdf"], False, "never leaves my-case"), (["outside.pdf", P], False, "never takes a file from outside"),
         (["my-case/00-inbox/a.pdf", P, "my-case/05-work/Northwind/PA_T4_2025.pdf", W], True, "files a paper and empties the older layout")]
for args, moves, name in MOVES:
    with tempfile.TemporaryDirectory() as t:
        for f in ("my-case/00-inbox/a.pdf", "my-case/00-inbox/b.pdf", "my-case/05-work/.keep", "my-case/05-work/Northwind/PA_T4_2025.pdf", "my-case/03-language/.keep",
                  "my-case/09-submitted-ircc-mail/mail.pdf", "my-case/99-archive/taken.pdf", "outside.pdf", "templates/my-case/README.md"):
            os.makedirs(os.path.dirname(os.path.join(t, f)), exist_ok=True)
            open(os.path.join(t, f), "w").write(f)
        snap = lambda: {os.path.relpath(os.path.join(d, f), t): open(os.path.join(d, f)).read() for d, _, fs in os.walk(t) for f in fs if f != ".keep"}
        before = snap()
        r = subprocess.run([sys.executable, FILE, *args], cwd=t, text=True, capture_output=True)
        after, case = snap(), os.path.join(t, "my-case")
        if moves:
            ok = r.returncode == 0 and after.get(P) == args[0] and after.get(W) == args[2] and after.pop("my-case/README.md", None) is not None \
                and sorted(after.values()) == sorted(before.values()) and not any(os.path.exists(os.path.join(case, d)) for d in ("05-work", "03-language")) \
                and os.path.exists(os.path.join(case, "09-submitted-ircc-mail/mail.pdf"))
        else:
            ok = r.returncode == 1 and "Nothing moved" in r.stderr and before == after
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {'file_docs.py':18} {name}" + ("" if ok else f"\n{r.stdout}{r.stderr}"))
total = len(CASES) + len(FOLDERS) + len(MOVES)
print(f"\n{total - fails}/{total} passed")
sys.exit(1 if fails else 0)
