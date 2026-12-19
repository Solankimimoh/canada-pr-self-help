---
name: pr-review
description: Full-file review before the person submits their Express Entry profile or their e-APR after an invitation (ITA). Runs the consistency checker and final checker over the whole case, matches the IRCC checklist, and lists what is left. Use for /pr-review, "am I ready to submit", or after an ITA.
---
# Full review before submitting (Step guide)
1. Ask which step (AskUserQuestion): (a) Express Entry profile (b) e-APR after an invitation (ITA) (c) I don't understand — explain please.
2. For (b): ask the ITA date and save it in status.md. Quote the deadline from the "Apply for permanent residence" page in the path map. Ask the person to type the document list from their IRCC account checklist (you never log in); compare it with documents.md and add any missing rows. If documents.md has no "After ITA" rows, run `/pr-documents` steps first. Check `history.md` (personal history): every person who fills Schedule A, the full period the quoted rule covers, no gaps — missing or empty = must-fix. Check each country in history.md lived 6+ months in a row has a police certificate row (quote the rule and its exceptions: a row the exceptions exclude, e.g. Canada, is a must-fix to remove).
3. Run **consistency-checker** over all files in `my-case/` (profile, documents.md, every document).
4. Run **final-checker** on the whole file → ✅ READY TO SUBMIT / 🔧 NEEDS FIX / 🛑 SEE A PROFESSIONAL.
5. Show: verdict · must-fix list (max 5, each with the official quote) · documents not Final · documents that expire before the deadline · long-wait items not started (e.g. foreign police certificates — quote the page's timing sentence) · honest-disclosure reminder (refusals, gaps, history — quote the misrepresentation page).
6. For (b) with verdict READY: make one file per IRCC box in `03-upload-ready` (`docs/FILING-GUIDE.md`, section 6), matched to the checklist the person typed. Show a table: IRCC box · person · file.
7. End with: "You submit yourself in your IRCC account. I never log in, pay or submit." Update status.md (stage, deadline).

Questions to the person (e.g. "which date is true?", "update status.md?") are always clickable choices (AskUserQuestion) with "I don't understand — explain please", never open questions. Any claim that is not in a quote is removed or marked "not checked on the official site".
