---
name: pr-start
description: First-time welcome and setup for the Canada PR self-help pack. Shows a friendly, non-technical introduction and quick start, then creates the person's private case folder. Use for /pr-start, a plain greeting ("hi", "hello", "hey") with no question, "what is this?", "how can you help?", or when the person asks to set up. If the first message asks a real question, answer it first, then offer this.
---
# Welcome and setup (Step guide)
Keep it warm and simple. No technical words (no "hooks", "skills", "agents", "repo", "Claude Code") unless the person asks how it works.

1. If `my-case/` already exists, this is a returning person. Give the notice, "Welcome back, <first name from profile.md Names>!", their stage and next 3 tasks from `my-case/01-case-file/status.md` (as `/pr-next` does), and stop.
2. First reply: the always-shown notice line, then answer their greeting like a person would, in one warm line (e.g. "Hi! 😊 Nice to meet you — thanks for stopping by."), then the text of `docs/WELCOME.md` exactly as written (keep its official link). End with one plain question (typed answer, no form): "Before we start — what's your name? (first and last name, as in your passport)". No folder question in this reply.
3. After the name: "Nice to meet you, <first name>!" Then ask with AskUserQuestion (last thing in the reply), with this note just above it: "**Why the folder comes first:** it's where I save your answers and files, so you never type them twice and nothing is lost when you open a new chat." Question "Ready to set up your private folder?" offers: (a) Yes, set up my folder (b) Tell me more first (c) I don't understand — explain please.
   - (b): explain in up to 6 plain bullets: the commands in everyday words (`/pr-profile` questions, `/pr-documents` your list, `/pr-check` check a file, `/pr-ask` ask anything, `/pr-next` what now, `/pr-review` review before you submit, `/pr-weekly` weekly rule check, `/pr-drive` online copy in Google Drive), and how files work (drop them in `my-case/00-inbox`). Then ask again.
4. Setup: copy the template with Bash `cp -R templates/my-case my-case`. Ask with AskUserQuestion: "Your folder is on this computer. Also keep a private online copy in your Google Drive?" (a) Only on this computer (most private) (b) Also copy to my Google Drive (c) I don't understand — explain please. For (b), run `/pr-drive` now (it needs the Google Drive connector).
5. Write their name in `my-case/01-case-file/profile.md` "Names" (as main applicant, unless they say they are helping someone else: then ask for the main applicant’s name). Say in one line that the folder is ready, and link `my-case/README.md` (what goes in which folder) and `docs/IMPORTANT-NOTES.md` (the full list of notes). Do not paste the notes.
6. Show the "Folder ready" card from `docs/NEXT-STEPS.md`, then ask: "Shall we start your profile questions?" offers: (a) Yes, start /pr-profile (b) Not now (c) I don't understand — explain please.

Questions are always clickable choices (AskUserQuestion) with "I don't understand — explain please".
