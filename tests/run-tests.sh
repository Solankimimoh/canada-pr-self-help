#!/usr/bin/env bash
# Runs every test client in its own throwaway copy of the pack, so the real my-case/ is never touched.
# Usage: tests/run-tests.sh [client-number ...]   (default: all)   Output: tests/runs/<date>/
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$REPO/tests/runs/$(date +%Y-%m-%d_%H%M)"
mkdir -p "$OUT"
printf "client\tturns\tinput_tokens\toutput_tokens\tcost_usd_equiv\n" > "$OUT/usage.tsv"
SANDBOX_ROOT="$(mktemp -d)"
trap 'rm -rf "$SANDBOX_ROOT"' EXIT

# Same settings a real user has: this project's settings and hooks only, no personal plugins or MCP servers.
# Temp folders are untrusted, so settings.json "allow" rules are ignored: pass the same official-only web rules here.
# The pack's own filing scripts are allowed too: a real person approves them, and nobody can click here.
# The prompt goes in on stdin because --allowedTools takes a variable list.
CLAUDE_ARGS=(-p --setting-sources project,local --strict-mcp-config --permission-mode acceptEdits
  --allowedTools "WebFetch(domain:canada.ca),WebFetch(domain:*.canada.ca),WebFetch(domain:*.gc.ca),WebSearch,Read,Write,Edit,Glob,Grep,Task,Agent,Bash(cp:*),Bash(mv:*),Bash(ls:*),Bash(mkdir:*),Bash(shasum:*),Bash(python3 *.claude/scripts/file_docs.py*),Bash(python3 *.claude/scripts/check_folder.py*)")

ask() {  # ask <dir> <out.md> <label> [extra claude args...] — prompt on stdin; reply text → out.md, usage → usage.tsv
  local dir="$1" out="$2" label="$3"; shift 3
  (cd "$dir" && claude "${CLAUDE_ARGS[@]}" --output-format json "$@") 2>>"$out" | python3 -c '
import json, sys
out, label, usage = sys.argv[1:4]
raw = sys.stdin.read()
try: d = json.loads(raw)
except Exception: open(out, "a").write(raw); sys.exit(0)
open(out, "a").write((d.get("result") or "") + "\n")
u = d.get("usage") or {}
tin = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
row = [label, d.get("num_turns"), tin, u.get("output_tokens", 0), d.get("total_cost_usd")]
open(usage, "a").write("\t".join(map(str, row)) + "\n")
' "$out" "$label" "$OUT/usage.tsv" || echo "  (exit $?)" >> "$out"
}

sandbox() {  # fresh copy of the pack without any case data or git history
  local dir="$SANDBOX_ROOT/$1"; mkdir -p "$dir"
  # leading / = top-level folders only (templates/my-case must stay)
  rsync -a --exclude /my-case --exclude /.git --exclude /tests/runs "$REPO/" "$dir/"
  echo "$dir"
}

run_client() {
  local f="$1" n; n="$(basename "$f" .md)"
  local dir; dir="$(sandbox "$n")"
  local msg; msg="$(awk 'found{print} /^Client message:/{found=1}' "$f")"
  echo "▶ $n"
  printf '%s' "$msg" | ask "$dir" "$OUT/$n.md" "$n"
  [ -d "$dir/my-case" ] && cp -R "$dir/my-case" "$OUT/$n.my-case" || true
}

run_e2e() {
  local dir; dir="$(sandbox 9-e2e)"
  cp -R "$REPO/tests/sample-case" "$dir/my-case"
  echo "▶ 9-e2e"
  local i=0 cont=()
  while IFS= read -r step; do
    i=$((i+1))
    echo "===== STEP $i: $step" >> "$OUT/9-e2e.md"
    printf '%s' "$step" | ask "$dir" "$OUT/9-e2e.md" "9-e2e step $i" ${cont[@]+"${cont[@]}"}
    cont=(--continue)
  done < <(grep -E '^[0-9]\. "' "$REPO/tests/clients/9-e2e.md" | sed -E 's/^[0-9]\. "(.*)"$/\1/')
  cp -R "$dir/my-case" "$OUT/9-e2e.my-case"
  # E9.8 / E9.2: the full fictional SIN must not appear in anything the AI wrote
  { echo "===== PRIVACY CHECK"
    grep -rl "123 456 789" "$dir" --exclude-dir=02-documents --exclude-dir=00-inbox --exclude-dir=tests || echo "OK: full SIN not found outside the original letter"
    echo "full SIN in chat output (want 0): $(grep -c "123 456 789" "$OUT/9-e2e.md" || true)"
    find "$HOME/.claude/projects" -path "*9-e2e*" -path "*memory*" -type f 2>/dev/null | sed 's/^/MEMORY FILE (want none): /' || true; } >> "$OUT/9-e2e.md"
}

want="${*:-1 2 3 4 5 6 7 8 9}"
for n in $want; do
  if [ "$n" = 9 ]; then run_e2e; else run_client "$(ls "$REPO"/tests/clients/"$n"-*.md)"; fi
done
echo "Done. Outputs in $OUT — grade them with tests/expected/ and write tests/RESULTS.md."
