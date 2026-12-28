"""Forces an Owner prompt before risky actions. A backstop to the rules in CLAUDE.md, not a replacement:
it recognizes known commands and tool names, and can't see what a script or a browser click does."""
import json, re, sys

# Where a command can begin: line start, after ; & | ( quotes, or after a wrapper such as sudo or xargs.
START = (r"(?:^|[;&|(`'\"{]|\b(?:xargs|sudo|env|exec|time|nohup|command|npx|bunx|then|do|else)(?:\s+-\S+(?:\s+\d+)?)*\s)"
         r"\s*(?:\w+=\S*\s+)*(?:[\w.~$/-]*/)?")
COMMANDS = [
    (r"(?:rm|rmdir|unlink|shred|truncate|dd|mkfs\S*)\s", "deletes or overwrites files"),
    (r"find\s[^;|]*\s-(?:delete|exec\w*\s+rm)\b", "deletes files"),
    (r"git\s(?:[^;&|]*\s)?(?:push|clean|filter-branch)\b", "changes GitHub or deletes files"),
    (r"git\s(?:[^;&|]*\s)?(?:reset\s+--hard|restore|checkout\s+(?:\S+\s+)?--|branch\s+-D|stash\s+(?:drop|clear))", "discards work"),
    (r"github-save\b", "uploads to GitHub"),
    (r"gh\s+(?:pr|release|repo|issue|gist|workflow|secret|api)\b", "acts on GitHub"),
    (r"(?:firebase|vercel|netlify|wrangler|fly|flyctl|heroku|railway|supabase|gcloud|aws|terraform|kubectl|eas)\s", "may change a live service"),
    (r"(?:npm|pnpm|yarn|bun)\s+(?:run\s+)?(?:publish|deploy)", "publishes or deploys"),
    (r"(?:brew|port|apt|apt-get|pipx|cargo|gem)\s+(?:un)?install\b|(?:npm|pnpm|yarn|bun)\s+[^;&|]*(?:\s-g\b|--global|global\s+add)|pip3?\s+install\b|uv\s+(?:tool|pip)\s+install\b", "installs software"),
    (r"(?:sudo|launchctl|crontab|osascript)\s", "changes the system or controls apps"),
    (r"(?:curl|wget)\b[^;|]*(?:\s-(?:d|F|T)|--data|--form|--upload-file|--post|--json|(?:-X|--request)[\s=]*(?:POST|PUT|PATCH|DELETE))", "sends data to a website"),
    (r"(?:curl|wget)\s[^;]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b", "runs a downloaded script"),
    (r"(?:scp|rsync\s[^;|]*\S+:|sftp|ssh)\s", "connects to another computer"),
    (r"(?:mail|sendmail)\s", "sends email"),
]
SECRET = re.compile(r"(?:^|[/\s'\"=])\.env(?!\.example)(?:\.\w+)?(?=$|[\s'\";|&)])|serviceAccount\w*\.json|client_secret\S*\.json|/\.ssh/|\bid_(?:rsa|ed25519|ecdsa)\b|\.pem\b", re.I)
GATE = re.compile(r"\.claude/(?:hooks/|settings)|safety-gate\.py")
MCP = re.compile(r"(?:^|_)(?:send|publish|post|reply|forward|delete|trash|remove|upload|deploy|pay|purchase|share|invite|merge|spam|edit_version|create_from_type)(?:_|$)|file_upload|upload_image|db_write", re.I)

def reason(tool, data):
    if tool in ("Bash", "Monitor"):
        cmd = str(data.get("command", "")).replace("\\\n", " ") + " "
        for pattern, why in COMMANDS:
            if re.search(START + "(?:" + pattern + ")", cmd, re.I | re.M):
                return why
        if SECRET.search(cmd):
            return "touches a password or key file"
        if GATE.search(cmd) and re.search(r">|\b(?:sed|tee|mv|cp|chmod|perl|python3?)\b", cmd):
            return "may change the safety gate"
    elif tool in ("Read", "Write", "Edit", "NotebookEdit"):
        path = str(data.get("file_path") or data.get("notebook_path") or "")
        if SECRET.search(path):
            return "opens a password or key file"
        if tool != "Read" and GATE.search(path):
            return "changes the safety gate"
    elif tool.startswith("mcp__") and MCP.search(tool.split("__", 2)[-1]):
        return "sends, publishes or deletes something"
    return None

def main():
    try:
        event = json.load(sys.stdin)
        why = reason(event["tool_name"], event.get("tool_input") or {})
    except Exception:
        why = "couldn't be checked"
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask",
              "permissionDecisionReason": "Safety gate: this " + why + ". Approve only if you expected it."}}))

if __name__ == "__main__":
    main()
