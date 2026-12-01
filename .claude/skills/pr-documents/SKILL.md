---
name: pr-documents
description: Builds the person's own document list for their chosen Express Entry path from the official pages in the path map — one row per document per family member, split into "for the profile" and "after the invitation (ITA)" — marks long-wait items, and writes the case board. Use for /pr-documents after a path is chosen, or again after an ITA.
---
# Personal document list (Official-page finder)
The list is built for THIS person from their profile and the official pages — never a generic list.

1. Read `profile.md` (path, marital status, spouse coming, children, jobs, countries lived, status in Canada). Missing a fact the list depends on (e.g. countries lived, children)? Ask it first (numbered choices + "I don't understand — explain please").
2. Ask the **official-page finder** to read the document pages in `my-case/01-case-file/path-map.md` (program page, documents overview, language test, ECA, and the "After the invitation (ITA)" pages: apply page, police certificates, proof of funds, Schedule A personal history, medical exam, upload formats). Return each required document with its quote and who it applies to.
3. Apply each quoted rule to the person's facts, one row per document per person:
   - one police certificate row per country per person (you, spouse, children 18+) that matches the quoted 10-year / 6-months-in-a-row / age-18 rule;
   - proof of funds only if the quoted rule says the path needs it (quote the exception when it doesn't);
   - marriage, divorce, birth (children) certificates only when the person's facts trigger the quoted rule;
   - one proof-of-work row per job in the profile (reference letter elements from the path map);
   - personal history (Schedule A) row per person who fills it, and copy `templates/my-case/01-case-file/history.md` to `my-case/01-case-file/history.md` if it is missing.
   Documents the official pages don't name (e.g. pay stubs, tax slips) may be added only as "Optional — your choice, extra proof", never as required.
4. Write `my-case/01-case-file/documents.md`: Document · Person (PA/SP/child) · Needed when (Profile / After ITA) · Status (Not started / In progress / Needs fix / Final) · Issue date · Expiry · Rule quote (short) · Official link. Profile items first, then After ITA.
5. Mark "⏳ start early" items (language test, ECA, foreign police certificates) and timing rules (police certificate issue date, medical exam after ITA, 60-day ITA window) — only with quotes.
6. Explain: drop files in `00-inbox`; check one file or a whole set (e.g. "check all my pay stubs") with `/pr-check`; after an ITA IRCC shows a personal checklist in your account — run `/pr-review` and type it in so we match it.
7. Next steps (max 3).
