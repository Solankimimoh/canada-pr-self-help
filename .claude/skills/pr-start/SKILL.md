---
name: pr-start
description: First-time welcome and setup for the Canada PR self-help pack. Shows a friendly, non-technical introduction and quick start, then creates the person's private case folder. Use for /pr-start, a plain greeting ("hi", "hello", "hey") with no question, "what is this?", "how can you help?", or when the person asks to set up. If the first message asks a real question, answer it first, then offer this.
---
# Welcome and setup (Step guide)
Keep it warm and simple. No technical words (no "hooks", "skills", "agents", "repo", "Claude Code") unless the person asks how it works.

1. If `my-case/` already exists, this is a returning person. Give the notice, "Welcome back!", their stage and next 3 tasks from `my-case/01-case-file/status.md` (as `/pr-next` does), and stop.
2. Show the always-shown notice line, then the text of `docs/WELCOME.md` exactly as written (keep its official link).
3. Ask with AskUserQuestion. "Ready to begin?" offers: (a) Yes, set up my private folder (b) Tell me more first (c) I don't understand — explain please.
   - (b): explain in up to 6 plain bullets: the commands in everyday words (`/pr-profile` questions, `/pr-documents` your list, `/pr-check` check a file, `/pr-ask` ask anything, `/pr-next` what now, `/pr-review` review before you submit, `/pr-weekly` weekly rule check), and how files work (drop them in `my-case/00-inbox`). Then ask again.
4. Setup: copy the template with Bash `cp -R templates/my-case my-case`. Ask where it should live with AskUserQuestion: (a) Here on this computer (recommended, private) (b) My Google Drive for desktop folder. For (b), tell them to move the folder there and create a shortcut themselves; never change sharing settings. (c) I don't understand — explain please.
5. Say in one line that the folder is ready, and link `docs/IMPORTANT-NOTES.md` for the full list of notes. Do not paste the notes.
6. Ask: "Shall we start your profile questions?" offers: (a) Yes, start /pr-profile (b) Not now (c) I don't understand — explain please.

Questions are always clickable choices (AskUserQuestion) with "I don't understand — explain please".
