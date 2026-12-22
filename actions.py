from pathlib import Path
import subprocess
import datetime
import re

APP_ALLOWLIST = {
    "safari": "Safari",
    "terminal": "Terminal",
    "visual studio code": "Visual Studio Code",
    "vs code": "Visual Studio Code",
    "antigravity": "Antigravity",
    "finder": "Finder",
    "notes": "Notes",
    "calendar": "Calendar",
    "calculator": "Calculator",
}

def handle_command(text: str, workspace: Path):
    t = text.lower().strip()

    if any(x in t for x in ("stop listening", "quit", "exit", "goodbye")):
        return "EXIT"

    if "what time" in t or "current time" in t:
        return datetime.datetime.now().strftime("It is %I:%M %p.")

    if t.startswith("open "):
        requested = t[5:].strip()
        app = APP_ALLOWLIST.get(requested)
        if not app:
            return "I can only open apps on my approved list: Safari, Terminal, VS Code, Antigravity, Finder, Notes, Calendar and Calculator."
        confirm = input(f"Open {app}? Type yes to confirm: ").strip().lower()
        if confirm != "yes":
            return "Cancelled."
        subprocess.run(["open", "-a", app], check=False)
        return f"Opening {app}."

    if "list my files" in t or "show my files" in t:
        items = sorted(p.name for p in workspace.iterdir() if p.name != ".gitkeep")
        return "Your assistant workspace is empty." if not items else "Files in your assistant workspace: " + ", ".join(items[:30])

    match = re.search(r"create (?:a )?file (?:called|named) ([\w .-]+)", t)
    if match:
        name = Path(match.group(1)).name
        if not name or name.startswith("."):
            return "That filename is not allowed."
        target = workspace / name
        if target.exists():
            return "That file already exists. I did not overwrite it."
        confirm = input(f"Create {target}? Type yes to confirm: ").strip().lower()
        if confirm != "yes":
            return "Cancelled."
        target.write_text("", encoding="utf-8")
        return f"Created {name} in the assistant workspace."

    return None
