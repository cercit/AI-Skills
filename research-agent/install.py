#!/usr/bin/env python3
"""Install the research-agent skill into Claude Code, Antigravity and Hermes.

  python install.py                      install to all three
  python install.py --only claude        or: antigravity, hermes
  python install.py --root D:\\Research   change where research folders are saved

Re-run any time after editing SKILL.md or scripts/. Copies are overwritten.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
HOME = Path.home()
DEFAULT_ROOT = SRC.parent / "Research"

TARGETS = {
    "claude": HOME / ".claude" / "skills" / "research-agent",
    "antigravity": HOME / ".gemini" / "antigravity" / "skills" / "research-agent",
    "hermes": HOME / "AppData" / "Local" / "hermes" / "skills" / "research" / "research-agent",
}
AGENT_FILE = HOME / ".claude" / "agents" / "research-agent.md"

AGENT_HEAD = """---
name: research-agent
description: Deep web research that ends in a saved, fact-checked markdown repo. Give it a research prompt; it searches the web, reads primary sources, logs every claim, fact-checks, writes report.md in a new local git folder and returns the location. Use when the user explicitly asks for a research agent or a delegated research run.
tools: Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch
---
"""


def body_of(skill_text):
    return re.sub(r"\A---\n.*?\n---\n", "", skill_text, count=1, flags=re.S)


def bake_paths(text, script_path):
    abs_script = str(script_path).replace("\\", "/")
    return text.replace("python scripts/new_research.py", f'python "{abs_script}"')


def install_skill(dest, root):
    if dest.exists():
        shutil.rmtree(dest)
    (dest / "scripts").mkdir(parents=True)
    shutil.copy2(SRC / "scripts" / "new_research.py", dest / "scripts" / "new_research.py")
    script = dest / "scripts" / "new_research.py"
    text = (SRC / "SKILL.md").read_text(encoding="utf-8")
    (dest / "SKILL.md").write_text(bake_paths(text, script), encoding="utf-8", newline="\n")
    (dest / "config.json").write_text(json.dumps({"research_root": str(root)}, indent=2), encoding="utf-8")
    return script


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=list(TARGETS) + ["agent"])
    ap.add_argument("--root", default=str(DEFAULT_ROOT))
    a = ap.parse_args()
    root = Path(a.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    names = [a.only] if a.only and a.only != "agent" else list(TARGETS)
    for name in names:
        dest = TARGETS[name]
        if name == "antigravity" and not (HOME / ".gemini").exists():
            print(f"skip {name}: ~/.gemini not found")
            continue
        if name == "hermes" and not (HOME / "AppData" / "Local" / "hermes" / "skills").exists():
            print(f"skip {name}: hermes skills folder not found")
            continue
        script = install_skill(dest, root)
        print(f"ok   {name:12} {dest}")
        if name == "claude":
            AGENT_FILE.parent.mkdir(parents=True, exist_ok=True)
            body = bake_paths(body_of((SRC / "SKILL.md").read_text(encoding="utf-8")), script)
            AGENT_FILE.write_text(AGENT_HEAD + body, encoding="utf-8", newline="\n")
            print(f"ok   {'claude agent':12} {AGENT_FILE}")
    print(f"research folders will be saved under: {root}")


if __name__ == "__main__":
    sys.exit(main())
