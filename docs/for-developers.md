# For developers

## How it is built
It is a Claude Code project pack. There is no app and no server.

| Part | Where | What it does |
|---|---|---|
| Core rules | `CLAUDE.md` | Notice line, sources, quote-first, safety rules, answer format |
| Commands | `.claude/skills/pr-*/SKILL.md` | `/pr-start`, `/pr-profile`, `/pr-documents`, `/pr-check`, `/pr-ask`, `/pr-next`, `/pr-review`, `/pr-weekly` |
| Helpers | `.claude/agents/*.md` | Official-page finder, profile-path finder, document sorter, checklist checker, letter template helper, consistency checker, final checker |
| Safety scripts | `.claude/hooks/*.py` | `official_only.py` blocks non-official URLs (WebFetch, WebSearch, Bash, MCP browse tools). `answer_check.py` requires the notice and an official link. `session_start.py` shows case status and names files that are out of place (from `check_folder.py`). |
| Folder check | `.claude/scripts/check_folder.py` | Checks `my-case/` against [FILING-GUIDE.md](FILING-GUIDE.md): IRCC boxes, file names, second copies, 4 MB limit, older layout. Read-only. |
| Filing | `.claude/scripts/file_docs.py` | Moves files inside `my-case/`. Checks every move with `check_folder.py` first; if one is wrong, nothing moves. Never overwrites. |
| Scripts | `.claude/scripts/merge_pdfs.py` | Joins checked PDFs in date order into `my-case/03-upload-ready/`. Saves only there, never overwrites, uses pypdf or the macOS join tool. |
| Official links | `sources/path-maps/` | Checked pages for each program. Users copy them into `my-case/`. Only maintainers edit this folder. |
| Case template | `templates/my-case/` | Folder structure, `README.md` (simple folder guide for people), profile (Part A uses the CRS calculator's exact wording), ledger, case board |

## Testing
- `python3 tests/hook-selftest.py`: safety-script and folder checks.
- `python3 tests/merge-selftest.py`: PDF join checks (6 cases).
- `tests/run-tests.sh`: runs the 9 test clients through `claude -p`, each in a throwaway copy (live canada.ca reads). Usage is logged to `usage.tsv`.
- `tests/grade.sh`: an **independent** grader in a fresh folder that sees only the answer keys and the outputs, and spot-checks quotes live.
- Release gate: [`tests/expected/PASS-MARK.md`](../tests/expected/PASS-MARK.md). Details: [`tests/HOW-TO-TEST.md`](../tests/HOW-TO-TEST.md).

Measured cost: one full case stage (`/pr-next` → `/pr-check` → `/pr-review`) used about 390k input tokens (mostly cached) and 8k output tokens, about $2 at API prices.

## Contributing
- Never commit real case data. `/my-case/`, PDFs and images are git-ignored.
- When you change a rule or link, re-check it live on canada.ca, update `CHANGELOG.md`, and re-run the tests.
- See [MAINTENANCE.md](../MAINTENANCE.md) and the [design history](PROJECT-CONTEXT.md).
