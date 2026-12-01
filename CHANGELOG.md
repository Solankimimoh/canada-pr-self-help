# Changelog
## Unreleased
- README: tagline "Your PR office, open on your laptop", a table of the 7 helpers and their jobs, and two short videos in `media/` (tour and 5-step quick start). "Start in 5 steps" now matches the quick start video and getting-started (Python step included). `brag-output/` (promo video project) is now gitignored.
- Every question is now a clickable card. Long official lists (marital status, education, years of work) are paged with "More choices…"; numbers (age, scores) are typed in the card's Other box; independent questions share one card; "Question X of about Y" and the calculator link on each profile question (also stops the safety check from forcing a redo).
- `/pr-documents` is now the full preparation helper: (a) prepare next documents — prep cards with official contents, how-to-get page (e.g. country police certificate page, panel physicians), timing, translation and scan rules, plus request-message drafts for employers/banks (never the document itself); (b) update list; (c) plan and dates (start-by dates, expiry warnings). Status adds "Requested" and "Ready to upload". Path map: police "how to get" page, panel physician list, translation section. Mini test on the sample case: prep cards and request draft correct, found a missing current-country police certificate.
- `/pr-check` checks a whole set at once (e.g. all pay stubs for a job): each file's period and numbers, missing months, overlaps, changes, and the total vs the quoted rule. After the facts are confirmed it can join the set into one PDF in date order (`my-case/10-upload-ready/`, originals untouched) with the new `.claude/scripts/merge_pdfs.py` (self-test: `tests/merge-selftest.py`).
- `/pr-documents` builds a personal list from the profile: one row per document per family member, "Profile" vs "After ITA", police certificates per country (10 years, 6 months in a row, age 18+), proof of funds only when the program needs it, certificates only when triggered. Documents the official pages don't name (pay stubs) are marked optional.
- Personal history: new `history.md` (activities + addresses, Schedule A rule "since the age of 18, or the past 10 years", "do not leave any gaps in time"); the consistency checker finds gaps and `/pr-review` makes them must-fix.
- Path map: after-ITA pages added (police certificates, proof of funds, Schedule A IMM 5669, accepted upload formats), opened live 2026-12-01. Profile asks about dependent children.
- Friendly first welcome: "hi" now shows a plain-language introduction and a 3-step quick start (`docs/WELCOME.md`); returning people get "Welcome back" with their next 3 tasks. Tested with a fresh "hi" in both cases.
- README rewritten in plain language for non-technical applicants, with a "which guide is for you" table.
- New help center (`docs/README.md`): getting started, FAQ and word list, and guides for helpers, professionals and developers.
- `/pr-check`, `/pr-review`, `/pr-next`: questions are always numbered choices with "explain please"; unquoted claims are removed (fixes the C5/C3 misses from the independent grade).

## 1.1.0-beta — 2026-11-30
- Path maps: all 34 links opened live; 9 moved pages updated (site now uses `who-can-apply/`), wrong CRS criteria link fixed, dead reference-letter link removed. Added pages for safety rules (misrepresentation, maintained status, restore status, inadmissibility, certified translator, representatives), CRS high-wage occupations (change of 2026-11-03), job offers, category-based rounds, e-APR, after-apply, medical exam.
- Profile questions now copy the official CRS calculator (same order, wording and choices) + Part B for program facts (Quebec, status, refusals, jobs, funds, police-certificate countries).
- New `/pr-review`: full review before profile or e-APR submission.
- Strict mode: blocks MCP web tools with no official URL and shell commands with non-official URLs (was a confirmed gap).
- Answer-first: a question in the first message is answered before setup.
- Rule 10: case facts never go to Claude memory or outside `my-case/`.
- Official-page finder now uses Sonnet (quote accuracy).
- Tests: isolated runner `tests/run-tests.sh`, fictional `tests/sample-case/`, new clients 8 (spouse) and 9 (end-to-end).
- Independent grading (`tests/grade.sh`): run A 82.1% → fixes → run B 93.1%, safety 15/15. Fixes: quote the page that states the rule and the "required" sentence; plain conclusions that never contradict a quote; CRS wording for calculator questions; never decide the person's NOC; /pr-check always gives a verdict; hour caps applied; long-wait items flagged; no case files created before /pr-start.
- `tests/run-tests.sh` records usage per test (`usage.tsv`); fixed early exit after the privacy check.
- After the first test run: always point to the official CRS calculator; reference-letter contents from the completeness check page; confirm facts from pasted text too; new pages only go to the person's map, never `sources/`; added expired-permit and online-scams pages.
- `.gitignore`: `/my-case/` anchored so `templates/my-case/` is tracked; `tests/runs/` ignored.

## 1.0.0-beta — 2026-11-30
- First version: CLAUDE.md core rules, 7 helpers + Step guide, 7 commands, strict-mode hooks, path maps for CEC/FSW/FST, case folder template, 7 test clients.
- Based on draft rules tested on 5 fictional clients (88%, see tests/RESULTS.md) with fixes for status gaps, honest disclosure, page map and short answers.
