#!/usr/bin/env bash
# Runs on Claude Code SessionStart: pull --rebase every workspace repo.
for r in /g/agent-craftr-docs /g/co-agent /g/agentcraftr-backend /g/agentcraftr-frontend /g/saudasulf; do
  [ -d "$r/.git" ] || { echo "$r: not a git repo, skipped"; continue; }
  b=$(git -C "$r" branch --show-current)
  if out=$(timeout 60 git -C "$r" pull --rebase --autostash 2>&1); then
    echo "$r ($b): $(echo "$out" | tail -n1)"
  else
    git -C "$r" rebase --abort >/dev/null 2>&1
    echo "$r ($b): PULL FAILED - $(echo "$out" | tail -n1)"
  fi
done
exit 0
