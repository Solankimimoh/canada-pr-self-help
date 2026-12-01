---
name: pr-profile
description: Asks the person's profile questions one by one (clickable multiple choice with explain option), saves profile.md, then finds possible Express Entry paths (CEC, FSW, FST) from official pages. Use for /pr-profile or when the profile is missing.
---
# Profile questions and paths
The official CRS calculator is the main source for the questions. Ask its questions in its order, with its exact wording and its exact answer choices — nothing added, nothing missed.

## Before asking
1. Open the CRS calculator page live (link in `my-case/01-case-file/profile.md` Part A). Compare its questions with the Part A table. If a question was added, removed or reworded, use the page's version, update the table, and tell the person "the official tool changed on <date>".
   - If the tool's questions can't be read (interactive page), use the official CRS criteria page from the path map, and say so.

## Asking (Part A — the CRS calculator questions)
- One question at a time, in the tool's order. Skip the ones the tool skips (e.g. no spouse questions if single or the spouse is not coming; no 8a if no job offer).
- Up to 4 official choices → AskUserQuestion with those choices (exact wording). More than 4 (age, education, scores) → show the official choices as a numbered list in text and let the person type the number.
- Always also offer "I don't understand — explain please". If chosen: explain simply with an example, quoting the tool's own help text, then ask again.
- Language scores: ask the person to read them from the official result paper, per skill. Don't convert scores yourself unless you quote the official conversion table.
- Confirm each answer, then save it in the table.

## Asking (Part B — facts the programs need)
Then ask Part B of profile.md in its order (Quebec plan, status, gaps, refusals, criminal/medical, each job, ECA, funds and family size, countries lived 6+ months, dependent children, passport last 4 digits).
- Any "yes" to a gap, work after expiry, refusal, or criminal/medical question → note it and apply CLAUDE.md rule 7 (stop and see a licensed professional, with official links). Keep collecting the other facts.

## Then
- Call the **profile-path-finder** helper. Show programs: likely / not yet / needs info, with quotes and math.
- Tell the person to run the official CRS calculator themselves with the same answers (link), and type back their score. Save it in Part A.
- Ask them to choose a path (AskUserQuestion). Copy the matching map from `sources/path-maps/` into `my-case/01-case-file/path-map.md` (plus `common.md`). This map is used for every later question.
- Update status.md: stage = "Path chosen".
