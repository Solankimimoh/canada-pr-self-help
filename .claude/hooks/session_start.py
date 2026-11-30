#!/usr/bin/env python3
"""SessionStart hook: shows case status + reminders. Read-only, no network."""
import os, re, datetime
root = os.environ.get("CLAUDE_PROJECT_DIR", ".")
status = os.path.join(root, "my-case", "01-case-file", "status.md")
print("Canada PR Self-Help: follow CLAUDE.md. Always-shown notice on every reply.")
if not os.path.exists(status):
    print("No my-case/ folder yet. If the person asks a question, answer it first (CLAUDE.md), then offer /pr-start.")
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
