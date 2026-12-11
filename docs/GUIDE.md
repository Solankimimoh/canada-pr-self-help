# User guide

> New here? Start with [Getting started](getting-started.md). Words like CRS or ITA are explained in the [FAQ](FAQ.md).

## 1. First time
1. Open this folder in the Claude desktop app → **Code** tab.
2. Type `/pr-start`. Your private `my-case/` folder is created from `templates/my-case/`.
3. Type `/pr-profile` and answer the questions. Part A is the official CRS calculator's own questions, in its order and wording; Part B is what the programs need beyond that (click options; choose "explain please" any time).
4. Run the official **Come to Canada** tool and **CRS calculator** yourself with the same answers (links are shown). Type back your score.
5. Choose your path. Its official pages are saved in `my-case/01-case-file/path-map.md`, so they are never searched again.

## 2. Documents
- `/pr-documents` builds your case board (`my-case/01-case-file/documents.md`). Run it again any time: choose "Prepare my next documents" for prep cards (`prep-cards.md`: what it must contain, where and how to get it, timing, translation, scan rules) and request-message drafts for your employer or bank (in `01-case-file/drafts`, you send them), or "My plan and dates" for start-by dates and expiry warnings.
- Drop files in `my-case/00-inbox/` in any order. Then `/pr-check` for one file, or say "check all my pay stubs" to check a whole set: it lists each file's period and numbers, finds missing months or overlaps, adds up the total, and can join the set into one PDF in date order (saved in `10-upload-ready`, originals untouched).
- After an invitation (ITA): run `/pr-documents` again for the after-ITA list (police certificates per country, proof of funds if your program needs it, medical exam, personal history), fill `my-case/01-case-file/history.md` (activities and addresses with no gaps), then `/pr-review`.
- Verdicts: ✅ READY · 🔧 NEEDS FIX · 🛑 SEE A PROFESSIONAL.

## 3. Every day / week
- `/pr-next` — next 3 tasks and deadlines (no web reads, cheap).
- `/pr-ask` — any question, answered from official pages with quotes.
- `/pr-weekly` — once a week: what changed and whether it affects you.
- `/pr-review` — before you submit your Express Entry profile, and again after an invitation (ITA) before the e-APR.

## 4. Google Drive (optional)
Want an online copy? Connect Google Drive in Claude (Settings → Connectors), then type `/pr-drive`. It makes a private folder **Canada PR – my case** in your Drive and copies your case there (not the inbox). Your computer folder stays the main copy: when the helper says your online copy is out of date, type `/pr-drive` again (only new or changed files are copied). The helper never shares it; if you share it, share only with your spouse/partner, never "anyone with the link".

## 5. Folder structure
`00-inbox` · `01-case-file` (everything the helper writes: status, profile, path map, source ledger, case board, FAQ, notes, `drafts/`) · `02-identity-civil` · `03-language` · `04-education` · `05-work` · `06-status-in-canada` · `07-police-medical` · `08-forms-letters` (signed/final only) · `09-submitted-ircc-mail` · `10-upload-ready` (joined PDFs you check before uploading) · `99-archive`
File names: `PA_` principal applicant, `SP_` spouse/partner, e.g. `PA_Passport_2026-11.pdf`.
