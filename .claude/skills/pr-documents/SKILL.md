---
name: pr-documents
description: Full PR document preparation for the person's Express Entry path — builds their own list (one row per document per family member, "Profile" vs "After ITA"), then helps prepare each document (what it must contain, where and how to get it, timing, translation, scan format), drafts request messages for employers and banks, plans dates backwards from deadlines, and tracks what is ready to upload. Use for /pr-documents, "what documents do I need", "how do I get X", "help me prepare X", or after an ITA.
---
# PR document preparation (Official-page finder)
Everything comes from the official pages in `my-case/01-case-file/path-map.md`, applied to THIS person's facts. Every rule has a quote and link.

**Start:** older folder without `01-case-file/drafts/`? Create it and move (mv) helper-written files (`*_draft.md`, tallies, notes) out of the document folders into it; tell the person in one line. Older layout (`02-identity-civil`…) or anything out of place → offer to tidy it (`docs/FILING-GUIDE.md`, section 7): show the moves, wait for a yes. Then: if `documents.md` has rows, ask (AskUserQuestion): (a) Prepare my next documents (b) Update my list (new facts or ITA) (c) My plan and dates (d) I don't understand — explain please. No rows yet → do A, then offer B.

## A. Build or update the list
1. Read `profile.md` (path, marital status, spouse coming, children, jobs, countries lived, status in Canada). Missing a fact the list depends on? Ask it first (clickable choices).
2. **Official-page finder** reads the document pages in the path map (program, documents overview, language test, ECA, and "After the invitation (ITA)": apply page, police certificates, proof of funds, Schedule A, medical, upload formats). It returns each required document, its quote, and who it applies to.
3. One row per document per person:
   - police certificate per country per person (you, spouse, children 18+) matching the quoted 10-year / 6-months-in-a-row / age-18 rule and its quoted exceptions (e.g. time before age 18, time spent in Canada → no row, say "likely **not needed**" with the quote);
   - proof of funds only if the quoted rule says the path needs it (quote the exception when not);
   - marriage, divorce, birth (children) certificates only when the facts trigger the quoted rule;
   - proof of work per job; personal history (Schedule A) per person who fills it (copy `templates/my-case/01-case-file/history.md` if missing);
   - not in English or French → add a "certified translation" row (quote the translator rule).
   Documents the pages don't name (pay stubs, tax slips) → "Optional — extra proof", never required.
4. Write `documents.md`: Document · Person · Needed when (Profile / After ITA) · Status (Not started / Requested / In progress / Needs fix / Final / Ready to upload) · Issue date · Expiry · Rule quote · Official link. Mark ⏳ long-wait items.

## B. Prepare a document (pick the next 1–3 not Final; long-wait first)
For each, write a prep card in `my-case/01-case-file/prep-cards.md` and show it:
- **What it must contain:** the official list, quoted (e.g. bank letter items, reference letter items).
- **Where and how to get it:** the official how-to page (police certificate country page from the "how to get" list, panel physician list, approved language tests, ECA organizations).
- **Timing:** issue-date, validity and expiry rules, quoted (current-country police certificate, 2-year language results, 12-month medical, passport).
- **Translation and scan:** certified translator rule if needed; scan rules (e.g. colour) and accepted formats, quoted.
- **Who:** the person, or the family member who must get it.
- **Done when:** drop it in `00-inbox` → `/pr-check`.
If someone else issues it (employer letter, bank letter): offer a **request message** draft listing exactly the official items, filled only with the person's confirmed facts, saved to `01-case-file/drafts/<PERSON>_Request_<Type>_draft.md`. The person sends it. Never write the document itself as if from the employer, bank or police; never add duties or facts.

## C. Plan and dates
In `status.md`, add a short plan: each document's "start by" date, working back from known deadlines (60-day ITA window if invited, expiry dates, long waits). Warn about anything that expires before the expected submission date. Dates only from quotes or the person's documents.

## Always
- Status changes go to `documents.md` and `status.md`. `/pr-check` makes the upload files in `03-upload-ready`.
- After an ITA: ask the person to type the IRCC checklist; add every item missing here (`/pr-review` does the final match).
- Next steps (max 3). Questions are clickable choices with "I don't understand — explain please".
