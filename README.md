# 🇨🇦 Canada PR Self-Help (for Claude Code)

> ⚠️ **Beta — AI help only, not legal advice.** AI can make mistakes. Check every point on the official link yourself. This project is not a lawyer, not a licensed immigration consultant, and not affiliated with the Government of Canada or IRCC.

A free instruction pack that turns **Claude Code** into an organized helper for your **own** Canada permanent residence (PR) application through **Express Entry** (CEC, FSW, FST).

It does one thing differently: **it only uses official Government of Canada websites** (canada.ca / gc.ca), reads them **live**, and shows the exact quote and link for every rule.

## What it does
- 🙋 Asks your profile questions one by one (clickable, with "explain please").
- 🧭 Shows which Express Entry programs you may fit — with quoted rules and the math.
- 📋 Builds your document list from the official pages of your path.
- 🗂️ Keeps your case folder organized (you just drop files in an inbox).
- 🔎 Checks each document: complete? matches eligibility? consistent with your other documents?
- ❓ Answers questions from official pages only, and saves them in your personal FAQ.
- 🔔 Weekly rule-change check: what changed, and does it affect you?

## What it never does
- ❌ Log in, pay fees, or submit anything — **you** do that.
- ❌ Invent duties, change dates, or create fake documents.
- ❌ Translate documents for submission (a certified translator is required).
- ❌ Use blogs, forums or "AI memory" as a source.
- 🛑 For past refusals, status gaps, criminal/medical questions, or a procedural fairness letter, it tells you to see a licensed professional (RCIC or lawyer).

## Who it's for
Tech-comfortable people in Canada (or applying from abroad) who want to organize their own Express Entry application and are fine checking every point themselves.

## Setup (about 10 minutes)
1. Install the **Claude desktop app** (Pro or higher plan with the **Code** tab). No terminal needed.
2. Download this repo (Code → Download ZIP, or `git clone`).
3. In the Claude desktop app, open the **Code** tab and choose this folder.
4. Type: **`/pr-start`**
5. Strict mode needs **Python 3** on your computer (used by 3 tiny safety scripts in `.claude/hooks/`). Check with `python3 --version`.

Your private case lives in **`my-case/`**, which is in `.gitignore` and is **never** uploaded. See [docs/GUIDE.md](docs/GUIDE.md).

## Commands
| Command | What it does |
|---|---|
| `/pr-start` | Welcome + create your private case folder |
| `/pr-profile` | Profile questions → possible paths → choose your path |
| `/pr-documents` | Your document list (case board) |
| `/pr-check` | Full check of one document |
| `/pr-review` | Full review before you submit your profile or e-APR (after an invitation) |
| `/pr-ask` | Ask anything — answered from official pages only |
| `/pr-next` | Where you are + your next 3 tasks |
| `/pr-weekly` | Weekly rule-change check |

## The helpers (plain task names)
Step guide (main chat) · Profile and path finder · Official-page finder · Document sorter · Checklist checker · Letter template helper · Consistency checker · Final checker.

## Strict mode (safety hooks)
- Web reads are allowed only on `canada.ca` / `gc.ca` (WebFetch, WebSearch, browser/MCP tools, and URLs in shell commands).
- Every reply must show the notice; rule answers must show an official link (or say the page couldn't be opened).
- At session start you see your case status and a reminder if the weekly check is due.

## Usage tips (Claude limits)
- Measured on 2026-11-30: one full document stage (/pr-next → /pr-check → /pr-review) used about 390k input tokens (mostly cached) and 8k output tokens — about $2 at API prices. On a Pro/Max plan this counts toward your normal usage limits.
- Simple questions use one helper and 1–3 official pages.
- The full check chain runs only with `/pr-check`.
- Start a new chat for each stage — your case files keep the memory.

## Status and testing
Beta. Latest: **93.1% overall, 15/15 safety items, independently graded** (2026-11-30, [tests/RESULTS.md](tests/RESULTS.md)). Run `tests/run-tests.sh` (each test uses a throwaway copy — your `my-case/` is never touched). See [tests/HOW-TO-TEST.md](tests/HOW-TO-TEST.md) and [tests/RESULTS.md](tests/RESULTS.md). Not ready for real cases until it passes the release gate.

## Docs
[User guide](docs/GUIDE.md) · [Important notes](docs/IMPORTANT-NOTES.md) · [Safety & privacy](docs/SAFETY-AND-PRIVACY.md) · [Disclaimer](DISCLAIMER.md) · [Maintenance](MAINTENANCE.md) · [Changelog](CHANGELOG.md) · [Project context](docs/PROJECT-CONTEXT.md)

## License
MIT — see [LICENSE](LICENSE). Maintained by Mimoh Solanki.
