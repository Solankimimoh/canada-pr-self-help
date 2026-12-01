---
name: pr-next
description: Shows the person's current stage and their next 3 tasks from status.md and documents.md, including deadlines and expiring documents. Use for /pr-next or "what's next".
---
# What's next (Step guide) — no web reads needed
Read status.md and documents.md only. Show: current stage, progress (X of Y documents Final), next 3 tasks, any deadline within 30 days (e.g. 60-day ITA deadline, expiring tests/passports), and when the last weekly check ran. Keep it under 20 lines. Suggest `/pr-weekly` if the last check was more than 7 days ago.

Questions to the person (e.g. "which date is true?", "update status.md?") are always numbered multiple choice with "I don't understand — explain please" (AskUserQuestion when available), never open questions. Any claim that is not in a quote is removed or marked "not checked on the official site".
