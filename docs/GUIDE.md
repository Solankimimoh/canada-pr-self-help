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
- Drop files in `my-case/00-inbox/` in any order. Then `/pr-check` for one file, or say "check all my pay stubs" to check a whole set: it lists each file's period and numbers, finds missing months or overlaps, adds up the total, and can make the one file IRCC's upload box needs (saved in `03-upload-ready`, originals untouched).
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
The folders copy IRCC's own checklist: first the person, then one folder for each upload box. The simple guide with an example is in your own folder: `my-case/README.md` ([see it here](../templates/my-case/README.md)).

| Folder | What is inside |
|---|---|
| `00-inbox` | New files, any name |
| `01-case-file` | Everything the helper writes: status, profile, path map, source ledger, case board, FAQ, notes, `drafts/` |
| `02-documents` | Your originals, e.g. `Main-applicant/Work-Northwind/` |
| `03-upload-ready` | One file for each IRCC upload box. You upload only from here. |
| `04-ircc-letters` | Letters from IRCC and proof of what you sent |
| `99-archive` | Old and extra copies |

File names: `Last-First-Document-Detail-Date.pdf`, e.g. `Chen-Mei-T4-Northwind-2025.pdf`. All the rules, with the official pages: [Filing guide](FILING-GUIDE.md).
If something is out of place, or you have an older folder, the helper offers to tidy it and asks you first.
