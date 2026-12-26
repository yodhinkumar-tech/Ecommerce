#!/usr/bin/env bash
# Tests the drafts in a throwaway plugin. Installs nothing. Uses your Claude plan's usage.
# Usage: tests/run.sh [case name or glob] [extra `claude plugin eval` options]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/.claude-plugin"
echo '{"name":"ecom-drafts","version":"0.0.1","description":"Local test copy"}' > "$tmp/.claude-plugin/plugin.json"
cp -r "$root/skill-drafts" "$tmp/skills"
cp -r "$root/agent-drafts" "$tmp/agents"
cp -r "$root/tests/cases" "$tmp/evals"
case_name="${1:-*}"
[ $# -gt 0 ] && shift
cd "$tmp"
claude plugin eval . --trust-plugin --no-publish --case "$case_name" --runs 3 -j 6 \
  --judge-model sonnet --max-cost-usd 10 --disallow-tools Agent TaskStop --output-dir "$tmp/out" "$@"
