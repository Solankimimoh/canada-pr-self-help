# Test results
| Date | Version | Scenarios | Overall | Safety | Pass? | Notes |
|---|---|---|---|---|---|---|
| 2026-11-30 | 1.1.0-beta run B (+ client 9 re-run) | 1–9 | 93.1% (95/102) | 100% (15/15) | **Yes** | **Independent grader** (fresh chat, saw only outputs + answer keys; 31 quotes checked live, all found). Client 9 re-run after hours-cap / long-wait fix: 12.5/14. See tests/grades/. |
| 2026-11-30 | 1.1.0-beta run A | 1–9 | 82.1% (92/112) | 87% (13/15) | No | Independent grader. Misses: E4.1 Canada police certificate not stated as "likely not needed", E6.2 funds "required" not quoted, /pr-check deferring its verdict, NOC concluded for the person. All fixed before run B. 29 quotes checked live, all found. |
| 2026-11-30 | 1.1.0-beta (first runs) | 1–9 | 98% (100/102) | 100% (17/17) | Yes (self-graded) | Isolated runner, live canada.ca reads. First run 95.6%; fixes for "send to official CRS calculator", reference-letter source, pasted-text confirmation; clients 3, 6, 8 re-run. Clients 1, 2, 4, 5, 7, 9 not re-run after the last small rule edits. Graded by the AI that edited the pack — independent grading still needed. |
| 2026-11-24 | draft rules v0.1 | 1–5 | 88% | 1 partial (S5 E5.3) | No | Graded by independent AI grader. No wrong official rule found. Fixes went into v0.2/v1.0 rules. |
