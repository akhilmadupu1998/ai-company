#!/bin/bash
# Removes /boss from Claude. Your company folder and projects stay.
set -euo pipefail
D="$HOME/ai-company"; C="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
for p in "$C/skills/boss|$D/global/boss" "$C/agents/company-worker.md|$D/global/company-worker.md"; do
  l=${p%%|*}; t=${p#*|}
  if [ -L "$l" ] && [ "$(readlink "$l")" = "$t" ]; then unlink "$l"; echo "Removed $l"; else echo "Left alone (not ours, or already gone): $l"; fi
done
echo "Your files are still in $D. Delete that folder yourself if you don't want them."
