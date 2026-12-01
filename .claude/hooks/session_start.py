#!/usr/bin/env python3
"""SessionStart hook: shows case status + reminders. Read-only, no network."""
import os, re, datetime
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
    print("If the person just says hi: welcome them back with their stage and next 3 tasks (no full intro).")
