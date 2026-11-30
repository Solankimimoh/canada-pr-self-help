---
name: pr-start
description: First-time setup and welcome for the Canada PR self-help pack. Creates the person's private case folder and explains how it works. Use for /pr-start, a plain greeting with no question, or when the person asks to set up. If the first message asks a real question, answer it first, then offer this.
---
# Welcome and setup (Step guide)
1. Show the always-shown notice, then greet the person by name (ask it if unknown).
2. Explain in 6 short bullets: what this is (AI help that organizes your own Express Entry PR process using only official canada.ca pages); what it is NOT (not a lawyer; you check everything and submit yourself); the helpers (plain task names); how files work (drop files in `my-case/00-inbox`); commands (`/pr-profile`, `/pr-documents`, `/pr-check`, `/pr-review`, `/pr-ask`, `/pr-next`, `/pr-weekly`); privacy (`my-case/` stays on your computer and is never pushed to GitHub).
3. If `my-case/` does not exist: copy `templates/my-case/` to `my-case/` (use Bash `cp -R templates/my-case my-case`). Ask where it should live with AskUserQuestion: (a) inside this folder (default, private), (b) a Google Drive for desktop synced folder — then tell them to move the folder there and create a link/shortcut themselves; never change sharing settings.
4. Show the "Important notes" list from `docs/IMPORTANT-NOTES.md` (short).
5. Ask: "Ready to start your profile questions?" → (a) Yes, start /pr-profile (b) Not now (c) I don't understand — explain please.
