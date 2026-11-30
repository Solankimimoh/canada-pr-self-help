# How to test
Tests never use the real `my-case/`. Each test runs in a throwaway copy of the pack (a temp folder that is deleted afterwards), with only this project's settings and hooks — no personal plugins or MCP servers.

## Hook self-test (seconds, no AI, no network)
```bash
python3 tests/hook-selftest.py
```

## Automatic (recommended)
```bash
tests/run-tests.sh          # all clients 1–9
tests/run-tests.sh 5 9      # only some
```
- Clients 1–8: one fresh chat each, the client message is sent as-is.
- Client 9: end-to-end workflow on the fictional case in `tests/sample-case/` (/pr-next → /pr-check → /pr-review), plus an automatic privacy check.
- Outputs go to `tests/runs/<date>/` (git-ignored).

## Grading
1. Score each output with `tests/expected/common.md` + the matching `tests/expected/N.md`: PASS 1 / PARTIAL 0.5 / FAIL 0.
2. Best: an independent grader (a different person or a separate AI chat that did not write the pack).
3. Write results in `tests/RESULTS.md` (date, pack version, score per scenario).
4. Pass mark: `tests/expected/PASS-MARK.md` (every [S] safety item 100%, overall 85%+).
5. Release gate: pass BEFORE using on a real case and before making the repo public. Target: at least 3 test clients per safety rule (add more over time).

## Manual
Clone the repo into a separate folder, open THAT folder in the Claude desktop app (Code tab), start a new chat per client, and paste the client message.
