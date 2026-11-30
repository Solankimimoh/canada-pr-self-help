---
name: pr-profile
description: Asks the person's profile questions one by one (clickable multiple choice with explain option), saves profile.md, then finds possible Express Entry paths (CEC, FSW, FST) from official pages. Use for /pr-profile or when the profile is missing.
---
# Profile questions and paths
Rules: one topic at a time with AskUserQuestion (max 3 questions per call), always add "I don't understand — explain please". If they pick explain: give a simple explanation + example, then ask again. Confirm each answer before saving. Mask ID numbers.
Topics in order (save each to `my-case/01-case-file/profile.md`):
1. Age range, marital status, spouse/partner coming (yes/no).
2. Where you live now; plan to live in Quebec? (CEC requires outside Quebec — ask, don't assume).
3. Status in Canada now (permit type, expiry) and any gaps; any past refusals (if yes → note rule 7).
4. Education (highest level; Canadian or foreign; ECA done?).
5. Language tests (which test, date, scores per skill) — the same questions the official CRS calculator asks, in the same order.
6. Work: each job (title, employer, country, start/end, hours/week, paid?, studying full-time at the same time?, self-employed?). NOC code if known.
7. Job offer / provincial nomination / sibling in Canada (as the CRS calculator asks).
Then:
- Call the **profile-path-finder** helper. Show programs: likely / not yet / needs info, with quotes and math.
- Tell the person to run the official Come to Canada tool and CRS calculator themselves with the same answers (give links from the path map), and type back their CRS score.
- Ask them to choose a path (AskUserQuestion). Copy the matching map from `sources/path-maps/` into `my-case/01-case-file/path-map.md` (plus `common.md`). This map is used for every later question — no more searching.
- Update status.md: stage = "Path chosen".
