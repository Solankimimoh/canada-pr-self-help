# For professionals: RCICs and lawyers

This page explains what the tool does and doesn't do, so you can review it or tell your clients about it.

## Scope
- Express Entry only: CEC, FSW and FST, for the person's **own** application.
- It organizes the person's facts and documents and quotes official pages. It does **not** represent anyone, give legal opinions, log in, pay, or submit.

## Built-in limits
- **Sources:** only canada.ca, *.canada.ca and *.gc.ca, read live. Scripts block every other site, and the instructions forbid answering from memory.
- **Quote-first:** every rule must be backed by an exact quote, the link, and the date it was checked. If a claim has no quote, the instructions say to remove it.
- **Referral triggers:** it stops and recommends an RCIC or lawyer for past refusals, criminal or medical inadmissibility, status gaps and unauthorized work or stay, and procedural fairness letters.
- **Integrity:** it refuses to add duties, change dates or translate documents for submission, and it explains the misrepresentation risk by quoting the official fraud page.
- **Decisions stay with the applicant:** it never picks the person's NOC, and it sends them to the official CRS calculator.
- **Privacy:** case files stay on the user's computer. ID numbers are masked to the last 4 digits in every file the tool writes.

## Evidence
On 9 test clients (easy to very hard), an independent grader scored the tool 93.1% and found all safety items correct (15/15) → [results](../tests/RESULTS.md). The answer keys are in [`tests/expected/`](../tests/expected/), and the core rules are in [`CLAUDE.md`](../CLAUDE.md).

## Known limits
- AI output can vary between runs, and a side remark sometimes appears without a quote.
- Rules change often. The tool reads live pages, and `/pr-weekly` compares them with the user's saved quotes, but the user must still check every point.

Feedback from licensed professionals is very welcome. Please open an issue on GitHub.
