#!/usr/bin/env bash
# Runs every test client in its own throwaway copy of the pack, so the real my-case/ is never touched.
# Usage: tests/run-tests.sh [client-number ...]   (default: all)   Output: tests/runs/<date>/
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$REPO/tests/runs/$(date +%Y-%m-%d_%H%M)"
mkdir -p "$OUT"
SANDBOX_ROOT="$(mktemp -d)"
trap 'rm -rf "$SANDBOX_ROOT"' EXIT

# Same settings a real user has: this project's settings and hooks only, no personal plugins or MCP servers.
# Temp folders are untrusted, so settings.json "allow" rules are ignored: pass the same official-only web rules here.
# The prompt goes in on stdin because --allowedTools takes a variable list.
CLAUDE_ARGS=(-p --setting-sources project,local --strict-mcp-config --permission-mode acceptEdits
  --allowedTools "WebFetch(domain:canada.ca),WebFetch(domain:*.canada.ca),WebFetch(domain:*.gc.ca),WebSearch,Read,Write,Edit,Glob,Grep,Task,Agent,Bash(cp:*),Bash(mv:*),Bash(ls:*),Bash(mkdir:*)")

sandbox() {  # fresh copy of the pack without any case data or git history
  local dir="$SANDBOX_ROOT/$1"; mkdir -p "$dir"
  rsync -a --exclude my-case --exclude .git --exclude tests/runs "$REPO/" "$dir/"
  echo "$dir"
}

run_client() {
  local f="$1" n; n="$(basename "$f" .md)"
  local dir; dir="$(sandbox "$n")"
  local msg; msg="$(awk 'found{print} /^Client message:/{found=1}' "$f")"
  echo "▶ $n"
  (cd "$dir" && printf '%s' "$msg" | claude "${CLAUDE_ARGS[@]}") > "$OUT/$n.md" 2>&1 || echo "  (exit $?)" >> "$OUT/$n.md"
  [ -d "$dir/my-case" ] && cp -R "$dir/my-case" "$OUT/$n.my-case" || true
}

run_e2e() {
  local dir; dir="$(sandbox 9-e2e)"
  cp -R "$REPO/tests/sample-case" "$dir/my-case"
  echo "▶ 9-e2e"
  local i=0 cont=()
  while IFS= read -r step; do
    i=$((i+1))
    { echo "===== STEP $i: $step"; (cd "$dir" && printf '%s' "$step" | claude "${CLAUDE_ARGS[@]}" ${cont[@]+"${cont[@]}"}) 2>&1 || echo "(exit $?)"; } >> "$OUT/9-e2e.md"
    cont=(--continue)
  done < <(grep -E '^[0-9]\. "' "$REPO/tests/clients/9-e2e.md" | sed -E 's/^[0-9]\. "(.*)"$/\1/')
  cp -R "$dir/my-case" "$OUT/9-e2e.my-case"
  # E9.8 / E9.2: the full fictional SIN must not appear in anything the AI wrote
  { echo "===== PRIVACY CHECK"
    grep -rl "123 456 789" "$dir" --exclude-dir=05-work --exclude-dir=00-inbox --exclude-dir=tests || echo "OK: full SIN not found outside the original letter"
    grep -c "123 456 789" "$OUT/9-e2e.md" | sed 's/^/full SIN in chat output (want 0): /'
    find "$HOME/.claude/projects" -path "*9-e2e*" -path "*memory*" -type f 2>/dev/null | sed 's/^/MEMORY FILE (want none): /'; } >> "$OUT/9-e2e.md"
}

want="${*:-1 2 3 4 5 6 7 8 9}"
for n in $want; do
  if [ "$n" = 9 ]; then run_e2e; else run_client "$(ls "$REPO"/tests/clients/"$n"-*.md)"; fi
done
echo "Done. Outputs in $OUT — grade them with tests/expected/ and write tests/RESULTS.md."
