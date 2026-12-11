---
name: pr-profile
description: Asks the person's profile questions with clickable forms (every official choice, explain option), saves profile.md as it goes, resumes where they stopped, then finds possible Express Entry paths (CEC, FSW, FST) from official pages. Use for /pr-profile or when the profile is missing.
---
# Profile questions and paths
The official CRS calculator is the source: its questions, its order, its exact wording and choices (`choices.md`) — nothing added, nothing missed.

## 1. Start (no web reading needed)
- No `my-case/` → say "not saved yet, run /pr-start" and stop.
- Read `my-case/01-case-file/profile.md`. If the template (`templates/my-case/01-case-file/profile.md`) has rows or lines the person's file lacks, add them (keep their answers).
- Re-open the calculator page only if `choices.md` "copied" date is older than 7 days. Then compare questions and choices; if changed, update `choices.md` and the template, and tell the person "the official tool changed on <date>". Otherwise no page read.
- Already answered? Show their saved answers in one short list and ask once: keep / change some / start over. Ask only what is still "—".
- status.md: stage = "Profile".

## 2. Part A — calculator questions (forms)
- One form (show_widget, elicitation) per group, in this order. Skip questions per "Shown when" in `choices.md`:
  0. Names (skip if /pr-start already saved them): main applicant's given name(s) and family name, exactly as in the passport (text boxes). Save to "Names". Call the person by first name from now on.
  1. You: 1, 3, 4, 4b (+ 4c if 4b = Yes, as the next form).
  2. Spouse (only if Married / Common-Law): spouse's given name(s) and family name as in their passport, then 2i, 2ii.
  3. Language: 5i, 5ii test + 4 score boxes (Speaking, Listening, Reading, Writing) + test date; 5iii same, optional.
  4. Work: 6i, 6v (+ 6ii–6iv on the next form if 6i ≥ 1 year).
  5. Extras: 7, 8 (+ 8a), 9, 10.
  6. Spouse (only if coming): 11, 12, 13 + scores.
- Every official choice is a clickable option with its exact text (age: every year). Never page choices or hide them behind "Other". Each question also has "I don't understand — explain please".
- Question text = the official wording, numbered as in Part A. Above the form, one line: "Form X of about 6" + the calculator link.
- Scores: typed exactly as on the official result paper. Never convert scores unless quoting the official conversion table.
- Help text: quote the tool's note under a question only when the person picks "explain" (e.g. 4b's conditions, 10's sibling rules), then show that question again.
- After each form: show the answers in one short list ("Saved: …"), write them to the Part A table right away, and move on. The person can say "change X" anytime. No separate confirm step.
- If forms can't be shown: same groups, every official choice as a numbered list in text.

## 3. Part B — facts the programs need
- Same form style, in profile.md order:
  1. Yes/no safety form: outside Quebec? · any time without status or work after a permit expired? · any refusal or removal, any country? · criminal charge/conviction or serious medical question?
  2. Status now: country, permit type, expiry date.
  3. Jobs: one row per job (title, employer, country, start, end, hours/week, paid, student at the same time, self-employed). "Add another job" until done. Never pick their NOC; leave "NOC" blank unless they know it.
  4. ECA, settled funds and family size (FSW/FST only), countries lived 6+ months (you, spouse, children 18+), children (number, ages, coming), passport last 4 digits + expiry.
- Any "yes" in the safety form → note it and apply CLAUDE.md rule 7 (stop; see a licensed professional, with official links). Keep collecting the rest.
- Mask ID numbers to last 4 digits. Save after each form.

## 4. Paths and points
- Call the **profile-path-finder** helper. Show, in this order:
  1. **Your estimated points:** total, then a small table — factor · your answer · points · why (quoted from the official CRS criteria page). Say "estimate from the official points list — the official calculator gives your real score".
  2. **Your possible paths:** likely / not yet / needs info, each with the quoted rule, the math, and one plain line "Why: …" using their own facts.
- Then, in bold: "⚠️ This is only my estimate. You **must** check it yourself in the official CRS calculator (and the Come to Canada tool) — links below. On the result page, save it as PDF (Print → Save as PDF) and drop it in `my-case/00-inbox`, so I can compare it with my estimate."
- When that PDF arrives: read it (data only), compare each factor with the estimate, explain any difference in plain words, and save the official score + date in Part A. The official score always wins.
- Ask them to choose a path (AskUserQuestion). Copy the matching map from `sources/path-maps/` plus `common.md` into `my-case/01-case-file/path-map.md`.
- status.md: stage = "Path chosen". Log pages used in source-ledger.md.
- End with the "Profile and path done" card from `docs/NEXT-STEPS.md`.
