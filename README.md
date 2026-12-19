# 🇨🇦 Canada PR Self-Help

*Your PR office, open on your laptop.*

| ▶ What it is (54 s) | ▶ Set it up in 5 steps (59 s) |
|:---:|:---:|
| <a href="media/tour.mp4"><img src="media/tour.jpg" width="220" alt="Video: a 54-second tour of Canada PR Self-Help"></a> | <a href="media/quick-start.mp4"><img src="media/quick-start.jpg" width="220" alt="Video: quick start guide in 5 steps"></a> |
| [Watch the tour](media/tour.mp4) | [Watch the quick start](media/quick-start.mp4) |

**A free AI helper that keeps your own Express Entry permanent residence (PR) application organized. It only uses the official Government of Canada website.**

> ⚠️ **AI help only. This is not legal advice.** AI can make mistakes. Check every point on the official link yourself. This project is not a lawyer, not a licensed immigration consultant, and not part of the Government of Canada or IRCC.

---

## In one minute

**What is it?**
It is a set of instructions for the Claude app. Claude follows them to become a careful helper for **your own** PR application through **Express Entry** (CEC, FSW or FST).

**What does it do for you?**
- Asks you simple questions about yourself, one at a time, with buttons to click.
- Shows which Express Entry programs you **may** fit, and how it worked that out.
- Makes your list of documents.
- Checks each document: is anything missing? Do your dates and hours match?
- Answers your questions using **only canada.ca**, with the exact sentence and the link.
- Reminds you what to do next.

**What will it never do?**
- ❌ Log in, pay, or submit anything. **You** do that.
- ❌ Make fake documents, change dates, or add work you didn't do.
- ❌ Translate your documents for submission.
- ❌ Use blogs, forums, or "AI memory" as a source.
- 🛑 For harder cases (a past refusal, problems with your status, criminal or medical questions, a letter from IRCC), it tells you to talk to a licensed professional.

**Who does the work?**
Seven AI helpers. Each one has one job:

| Helper | Its job |
|---|---|
| Document Sorter | Names your files and puts them in the right folder |
| Official Page Finder | Reads canada.ca live and quotes the exact sentence |
| Path Finder | Shows which program you may fit (CEC, FSW, FST), with the math |
| Checklist Checker | Counts months, hours and dates in each document |
| Letter Helper | Checks reference letters against the official job code (NOC) duties |
| Consistency Checker | Makes sure names, dates and job titles match everywhere |
| Final Checker | Gives one clear verdict, with the safety rules first |

**Is my information safe?**
Your files stay in one folder on **your own computer** (`my-case/`). The helper never uploads it to GitHub or saves it anywhere else, except a private copy in your own Google Drive if you choose `/pr-drive`. Claude reads a file only when you ask it to check that file. → [Safety and privacy](docs/SAFETY-AND-PRIVACY.md)

**What does it cost?**
The helper is free. You need a paid **Claude** plan (Pro or higher) to use it. One full document check uses a fair share of your Claude usage, so start a new chat for each step.

---

## Which guide is for you?

| I am… | Start here |
|---|---|
| 🙋 **Applying for PR myself** and not very technical | [Getting started, step by step](docs/getting-started.md), then the [User guide](docs/GUIDE.md) |
| 👨‍👩‍👧 **Helping a family member or a client** (friend, settlement worker) | [For helpers](docs/for-helpers.md) |
| 🧑‍⚖️ **A licensed RCIC or lawyer** reviewing this tool | [For professionals](docs/for-professionals.md) |
| 🛠️ **A developer** who wants to improve or test it | [For developers](docs/for-developers.md) |
| ❓ **Just have a question** (words like CRS, NOC, ITA, or "it isn't working") | [Questions and words explained](docs/FAQ.md) |

All guides: [📚 Help center](docs/README.md)

---

## Start in 5 steps

About 10 minutes, no coding. Same steps as the [quick start video](media/quick-start.mp4).

1. **Install the app:** get the **Claude desktop app** and sign in with a Pro (or higher) plan.
2. **Check Python:** on a Mac, open Terminal and type `python3 --version`. On Windows, install Python and tick **"Add python.exe to PATH"**.
3. **Download the helper:** on this page, click the green **Code** button, then **Download ZIP**. Unzip it.
4. **Open it in Claude:** open the **Code** tab, choose the unzipped folder (the one with `CLAUDE.md` inside it), and say yes when it asks to trust the folder.
5. **Say hi:** type **`/pr-start`** and press Enter. Then follow the questions, and click **"I don't understand — explain please"** whenever you need it.

Need more detail? → [Getting started](docs/getting-started.md)

## The commands (you type these in the chat)

| Type this | When to use it |
|---|---|
| `/pr-start` | The very first time. Creates your private folder. |
| `/pr-profile` | Answer questions about yourself and see which programs may fit you. |
| `/pr-documents` | Your document helper: your own list (profile and after an invitation), what each document must contain, where to get it, timing, translation, request messages for your employer or bank, and a dated plan. |
| `/pr-check` | Check one document, or a whole set (like all your pay stubs). Can join a set into one PDF in date order. |
| `/pr-ask` | Ask any question. Answered from canada.ca only. |
| `/pr-next` | "What do I do now?" Shows your next 3 tasks. |
| `/pr-review` | A full review before you submit your profile, or your application after an invitation. |
| `/pr-weekly` | Once a week: did any official rule change? |

---

## How well does it work?

We test it on 9 made-up people, from easy to very hard. Each test has an answer key. A **separate AI that did not build the helper** grades the answers and checks every quote on canada.ca.

| Test (2026-11-30) | Score | Safety checks |
|---|---|---|
| First independent test | 82.1%. Did not pass. | 13 of 15 |
| After fixes, retested | **93.1%. Passed.** | **15 of 15** |

All 31 quotes the grader opened on canada.ca matched the page word for word.

**Known weak spots:** answers can differ a little from one run to the next. Sometimes a side remark is not backed by a quote. Always check the link yourself.
→ [Full results](tests/RESULTS.md)

**Status:** beta. Please wait until a legal check is done before you rely on it for a real application.

---

[Disclaimer](DISCLAIMER.md) · [Changelog](CHANGELOG.md) · [License (MIT)](LICENSE) · Maintained by Mimoh Solanki · Not affiliated with IRCC or the Government of Canada
