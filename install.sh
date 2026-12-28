#!/bin/bash
# Installs or updates the AI company. Run: bash install.sh
# Copies this folder to ~/ai-company and adds two links so /boss works everywhere. No internet, no admin password.
set -euo pipefail
SRC=$(cd "$(dirname "$0")" && pwd -P); DEST="$HOME/ai-company"; C="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
stop() { echo "Stopped, nothing changed: $1" >&2; exit 1; }
case "$(uname -s)" in Darwin|Linux) ;; *) stop "this works on Mac and Linux. On Windows, use WSL.";; esac
python3 -c 'import sys; sys.exit(sys.version_info < (3, 9))' 2>/dev/null || stop "Python 3.9 or newer is needed, free: https://www.python.org/downloads"
[ -f "$SRC/global/boss/SKILL.md" ] || stop "run this from the unzipped folder."
[ ! -L "$DEST" ] || stop "$DEST is a link to another folder."
if [ -e "$DEST" ] && [ ! -f "$DEST/global/boss/SKILL.md" ]; then stop "$DEST already exists and is something else. Rename it first."; fi
check_link() { # link, target: ours or free
  if [ -L "$1" ]; then [ "$(readlink "$1")" = "$2" ] || stop "$1 already points somewhere else."
  elif [ -e "$1" ]; then stop "you already have $1. Rename it first."; fi
}
check_link "$C/skills/boss" "$DEST/global/boss"
check_link "$C/agents/company-worker.md" "$DEST/global/company-worker.md"

new=1; [ -d "$DEST" ] && new=0
echo "This will:"
if [ $new = 1 ]; then echo "  1. Copy the company to $DEST"; else echo "  1. Update $DEST. Your projects, board and lessons stay; other files you changed are saved in backups/ first"; fi
echo "  2. Add /boss and its helper to $C"
if [ "${1:-}" != "--yes" ]; then printf 'Continue? [y/N] '; read -r a || a=n; case "$a" in y|Y|yes) ;; *) echo "Nothing changed."; exit 1;; esac; fi

if [ "$SRC" != "$DEST" ]; then python3 -I - "$SRC" "$DEST" <<'PY'
import datetime, filecmp, pathlib, shutil, sys
src, dest = map(pathlib.Path, sys.argv[1:]); back = dest / "backups" / datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S"); saved = 0
for f in sorted(p for p in src.rglob("*") if p.is_file()):
    r = f.relative_to(src); to = dest / r
    if r.parts[0] in (".git", "backups") or "node_modules" in r.parts or r.parts[:2] in (("tools", "py"), ("tools", "models")) or f.name == ".DS_Store": continue
    if to.exists():
        if r.parts[0] == "workspace" or str(r) == "company/LESSONS.md" or filecmp.cmp(f, to, shallow=False): continue
        (back / r).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(to, back / r); saved += 1
    to.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, to)
if saved: print(f"{saved} replaced files are saved in {back}")
PY
fi
chmod +x "$DEST"/bin/* "$DEST/tools/use" "$DEST"/*.sh
mkdir -p "$C/skills" "$C/agents"
[ -L "$C/skills/boss" ] || ln -s "$DEST/global/boss" "$C/skills/boss"
[ -L "$C/agents/company-worker.md" ] || ln -s "$DEST/global/company-worker.md" "$C/agents/company-worker.md"
"$DEST/bin/check" || { echo "Copied, but the check above found a problem. Don't use /boss until it is fixed." >&2; exit 1; }
command -v claude >/dev/null || echo "Next, install Claude Code: https://code.claude.com/docs"
echo
echo "Done. Start a new Claude session in any folder and type:  /boss <any goal>"
echo "More free tools (voice, captions, page checks):  ~/ai-company/bin/setup-tools"
