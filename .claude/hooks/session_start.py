#!/usr/bin/env python3
"""SessionStart hook: shows case status + reminders. Read-only, no network."""
import os, re, datetime, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from check_folder import problems
root = os.environ.get("CLAUDE_PROJECT_DIR", ".")
status = os.path.join(root, "my-case", "01-case-file", "status.md")
print("Canada PR Self-Help: follow CLAUDE.md. Always-shown notice on every reply.")
if not os.path.exists(status):
    print("No my-case/ folder yet (first visit). If the first message is a greeting like \"hi\" or asks what this is, run /pr-start and show the friendly welcome from docs/WELCOME.md. If it asks a real question, answer it first (CLAUDE.md), then offer /pr-start in one line.")
else:
    text = open(status, encoding="utf-8").read()
    print("Current case status (from my-case/01-case-file/status.md):")
    print("\n".join(text.splitlines()[:25]))
    m = re.search(r"Last weekly check:\s*(\d{4}-\d{2}-\d{2})", text)
    if not m:
        print("Reminder: no weekly rule check yet. Suggest /pr-weekly.")
    else:
        days = (datetime.date.today() - datetime.date.fromisoformat(m.group(1))).days
        if days > 7:
            print(f"Reminder: last weekly rule check was {days} days ago. Suggest /pr-weekly.")
    case = os.path.join(root, "my-case")
    ledger = os.path.join(case, "01-case-file", "drive-copy.md")
    if os.path.exists(ledger):
        since = os.path.getmtime(ledger)
        skip = ("00-inbox", "99-archive")
        changed = [f for d, _, fs in os.walk(case) if not os.path.relpath(d, case).startswith(skip)
                   for f in fs if f not in (".keep", "README.md", ".DS_Store", "drive-copy.md")
                   and os.path.getmtime(os.path.join(d, f)) > since]
        if changed:
            print(f"Reminder: {len(changed)} file(s) changed since the last Google Drive copy. Suggest /pr-drive in one line.")
    messy = problems(case)
    if messy:
        print(f"Reminder: {len(messy)} thing(s) in my-case/ do not follow docs/FILING-GUIDE.md ({'; '.join(messy[:3])}{' …' if len(messy) > 3 else ''}). Offer in one line to tidy up: show every move first, wait for a yes, move with file_docs.py, never delete.")
    prof = os.path.join(root, "my-case", "01-case-file", "profile.md")
    m = re.search(r"Main applicant — given name\(s\): ([^·\n]*?) ·", open(prof, encoding="utf-8").read()) if os.path.exists(prof) else None
    name = m.group(1).strip() if m and m.group(1).strip() not in ("", "—") else ""
    by = f" by first name ({name})" if name else ""
    print(f"If the person just says hi: greet them warmly{by}, welcome them back with their stage and next 3 tasks (no full intro).")
