#!/usr/bin/env python3
"""Scaffold, check and finalize a research repo. Standard library only.

  new_research.py new "<title>" [--prompt TEXT | --prompt-file FILE] [--root DIR]
  new_research.py check <folder>
  new_research.py finalize <folder> [-m MESSAGE] [--force]

Research root, in order: --root, env RESEARCH_HOME, config.json next to this
script ("research_root"), then ~/Research.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = Path(__file__).resolve().parent
VERIFIED_OK = {"yes", "fixed", "weak"}
VERIFIED_ALL = VERIFIED_OK | {"dropped", "pending"}
DEFAULT_LABELS = ["CONFIRMED", "REPORTED", "ESTIMATE", "UNVERIFIED"]


def research_root(arg):
    if arg:
        return Path(arg).expanduser()
    env = os.environ.get("RESEARCH_HOME")
    if env:
        return Path(env).expanduser()
    for cfg in (HERE / "config.json", HERE.parent / "config.json"):
        if cfg.exists():
            try:
                root = json.loads(cfg.read_text(encoding="utf-8")).get("research_root")
                if root:
                    return Path(root).expanduser()
            except Exception:
                pass
    return Path.home() / "Research"


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:50].strip("-")) or "research"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


# ----------------------------------------------------------------- templates
def brief_md(title, prompt):
    return f"""# Brief: {title}

Created: {datetime.date.today().isoformat()}

## Prompt (verbatim)

~~~~
{prompt.strip() if prompt.strip() else "(paste the prompt here)"}
~~~~

## Extracted rules (fill in before searching)

- Subject:
- Source rules (first choice / allowed / banned):
- Labels: {", ".join(DEFAULT_LABELS)}
- Phrase to use when no official figure exists: no official figure
- Required answer order:
- Closing sections:
"""


PLAN_MD = """# Search plan

One block per answer section: the queries you will run and the primary source type to start from.

## Section 1

- Primary source type:
- Queries:
"""

SOURCES_MD = """# Sources

Every page actually opened. Tier 1 = the organisation itself, filing or regulator. Tier 2 = credible secondary (named reporter at a major outlet, analyst report). Tier 3 = weak (blog, forum, fan site, wiki, social); do not use tier 3 for facts unless the brief allows it.

Do not use the pipe character inside a cell.

| ID | URL | Publisher | Title | Published | Accessed | Tier |
|---|---|---|---|---|---|---|
"""

CLAIMS_MD = """# Claims ledger

One row per fact the report may use. Label comes from the brief. Verified is one of: pending, yes, fixed, weak, dropped.
Sources lists source IDs from sources.md, comma separated. Fact date is the date the fact refers to (a figure's period, an event date).
Do not use the pipe character inside a cell.

| ID | Claim | Label | Sources | Fact date | Verified | Note |
|---|---|---|---|---|---|---|
"""

FACTCHECK_MD = """# Fact-check log

Second pass, done after gathering. Re-open the source for every number, date, ranking, price and "first/only/largest".

## Counts

- yes:
- fixed:
- weak:
- dropped:
- conflicts:

## Conflicts (sources disagree, show both)

## Dropped claims (with reason)

## Freshness notes

## Don't use (rumours and unverifiable claims)
"""

REPORT_MD = """# Report

_not written yet_
"""


def readme_md(title, folder_name):
    return f"""# {title}

Status: draft
Created: {datetime.date.today().isoformat()}
Folder: {folder_name}

Local research repo (git, never pushed). Start with `report.md`.

| File | What it is |
|---|---|
| `report.md` | Final answer, in the order the brief asked |
| `00-brief.md` | The prompt as given, plus the extracted rules |
| `01-plan.md` | Search queries per section |
| `sources.md` | Every page opened: URL, publisher, dates, tier |
| `claims.md` | Claim ledger: label, sources, date, verified status |
| `fact-check.md` | Verification log, conflicts, dropped claims, Don't use |
| `notes/` | Short extracts per source |
"""


# ----------------------------------------------------------------- commands
def git(folder, *args):
    cmd = ["git", "-c", "user.name=research-agent", "-c", "user.email=research-agent@localhost", *args]
    return subprocess.run(cmd, cwd=folder, capture_output=True, text=True)


def cmd_new(a):
    root = research_root(a.root)
    root.mkdir(parents=True, exist_ok=True)
    prompt = a.prompt or ""
    if a.prompt_file:
        prompt = Path(a.prompt_file).read_text(encoding="utf-8", errors="replace")
    base = f"{datetime.date.today().isoformat()}-{slugify(a.title)}"
    folder = root / base
    n = 2
    while folder.exists():
        folder = root / f"{base}-{n}"
        n += 1
    write(folder / "README.md", readme_md(a.title, folder.name))
    write(folder / "00-brief.md", brief_md(a.title, prompt))
    write(folder / "01-plan.md", PLAN_MD)
    write(folder / "sources.md", SOURCES_MD)
    write(folder / "claims.md", CLAIMS_MD)
    write(folder / "fact-check.md", FACTCHECK_MD)
    write(folder / "report.md", REPORT_MD)
    (folder / "notes").mkdir(exist_ok=True)
    write(folder / "notes" / ".gitkeep", "")
    write(folder / ".gitignore", "*.tmp\n")
    if git(folder, "init", "-q").returncode == 0:
        git(folder, "add", "-A")
        git(folder, "commit", "-q", "-m", f"Scaffold research: {a.title}")
    rebuild_index(root)
    print(str(folder.resolve()))


def table_rows(path, id_prefix):
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and re.fullmatch(rf"{id_prefix}\d+", cells[0]):
            rows.append(cells)
    return rows


def norm_url(u):
    return u.strip().rstrip(".,;:)>]\"'").rstrip("/").lower()


def run_check(folder):
    errors, warnings = [], []
    sources = table_rows(folder / "sources.md", "S")
    claims = table_rows(folder / "claims.md", "C")
    brief = (folder / "00-brief.md").read_text(encoding="utf-8") if (folder / "00-brief.md").exists() else ""
    m = re.search(r"^- Labels:\s*(.+)$", brief, re.M)
    labels = [x.strip().upper() for x in m.group(1).split(",") if x.strip()] if m else DEFAULT_LABELS
    labels = set(labels) | {"CONFLICT"}

    src = {}
    for r in sources:
        if len(r) < 7:
            errors.append(f"sources.md {r[0]}: row has {len(r)} cells, need 7")
            continue
        sid, url, _pub, _title, published, accessed, tier = r[:7]
        src[sid] = {"url": url, "tier": tier, "published": published}
        if not re.match(r"https?://", url):
            errors.append(f"sources.md {sid}: URL missing or invalid")
        if not published or published in {"?", "-", "n/a", "unknown"}:
            warnings.append(f"sources.md {sid}: no published date")
        if not accessed:
            warnings.append(f"sources.md {sid}: no accessed date")
        if tier not in {"1", "2", "3"}:
            errors.append(f"sources.md {sid}: tier must be 1, 2 or 3")

    counts = {k: 0 for k in VERIFIED_ALL}
    for r in claims:
        if len(r) < 7:
            errors.append(f"claims.md {r[0]}: row has {len(r)} cells, need 7")
            continue
        cid, claim, label, srcs, fdate, verified, note = r[:7]
        v = verified.lower()
        if not claim:
            errors.append(f"claims.md {cid}: empty claim")
        if label.upper() not in labels:
            errors.append(f"claims.md {cid}: label '{label}' not in {sorted(labels)}")
        ids = [s.strip() for s in srcs.split(",") if s.strip()]
        if not ids:
            errors.append(f"claims.md {cid}: no source")
        for s in ids:
            if s not in src:
                errors.append(f"claims.md {cid}: source {s} not in sources.md")
            elif src[s]["tier"] == "3":
                warnings.append(f"claims.md {cid}: relies on tier 3 source {s}")
        if not fdate or fdate in {"?", "-", "n/a", "unknown"}:
            errors.append(f"claims.md {cid}: no fact date")
        if v not in VERIFIED_ALL:
            errors.append(f"claims.md {cid}: Verified '{verified}' not one of {sorted(VERIFIED_ALL)}")
        else:
            counts[v] += 1
        if v == "pending":
            errors.append(f"claims.md {cid}: still pending, fact-check not done")
        if v in VERIFIED_OK and label.upper() == "CONFIRMED" and ids and all(src.get(s, {}).get("tier") == "2" for s in ids):
            warnings.append(f"claims.md {cid}: CONFIRMED but only tier 2 sources; should it be REPORTED?")

    report_path = folder / "report.md"
    report = report_path.read_text(encoding="utf-8") if report_path.exists() else ""
    if not report.strip() or "_not written yet_" in report:
        errors.append("report.md not written")
    else:
        known = {norm_url(s["url"]) for s in src.values()}
        seen = set()
        for u in re.findall(r"https?://[^\s)>\]]+", report):
            nu = norm_url(u)
            if nu not in known and nu not in seen:
                seen.add(nu)
                errors.append(f"report.md cites URL not in sources.md: {u}")
        for token in ("TODO", "TBD", "[fill"):
            if token in report:
                errors.append(f"report.md still contains '{token}'")
    if not claims:
        errors.append("claims.md has no claim rows")
    return errors, warnings, counts, len(sources), len(claims)


def cmd_check(a):
    folder = Path(a.folder)
    errors, warnings, counts, ns, nc = run_check(folder)
    print(f"sources: {ns}   claims: {nc}   " + "  ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print("RESULT:", "FAIL" if errors else "PASS")
    sys.exit(1 if errors else 0)


def cmd_finalize(a):
    folder = Path(a.folder).resolve()
    errors, warnings, counts, ns, nc = run_check(folder)
    for w in warnings:
        print("WARN ", w)
    if errors and not a.force:
        for e in errors:
            print("ERROR", e)
        print("Not finalized. Fix the errors above, or pass --force to commit anyway.")
        sys.exit(1)
    readme = folder / "README.md"
    if readme.exists():
        t = readme.read_text(encoding="utf-8")
        status = f"Status: {'complete' if not errors else 'complete with open issues'} ({datetime.date.today().isoformat()}). {ns} sources, {nc} claims."
        t = re.sub(r"^Status:.*$", status, t, count=1, flags=re.M)
        write(readme, t)
    rebuild_index(folder.parent)
    msg = a.message or "Research complete"
    git(folder, "add", "-A")
    r = git(folder, "commit", "-q", "-m", msg)
    if r.returncode != 0 and "nothing to commit" not in (r.stdout + r.stderr):
        print("git commit note:", (r.stderr or r.stdout).strip())
    print("FOLDER:", folder)
    print("REPORT:", folder / "report.md")
    print("COUNTS:", "  ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    for f in sorted(p.relative_to(folder) for p in folder.rglob("*") if p.is_file() and ".git" not in p.parts and p.name != ".gitkeep"):
        print("FILE:  ", f)


def rebuild_index(root):
    rows = []
    for d in sorted((p for p in root.iterdir() if p.is_dir() and (p / "00-brief.md").exists()), reverse=True):
        title, status = d.name, ""
        rd = d / "README.md"
        if rd.exists():
            lines = rd.read_text(encoding="utf-8").splitlines()
            if lines and lines[0].startswith("# "):
                title = lines[0][2:].strip()
            for ln in lines:
                if ln.startswith("Status:"):
                    status = ln[len("Status:"):].strip()
                    break
        rows.append(f"| [{title}]({d.name}/report.md) | `{d.name}` | {status} |")
    text = "# Research index\n\n| Title | Folder | Status |\n|---|---|---|\n" + "\n".join(rows) + "\n"
    write(root / "INDEX.md", text)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("title")
    n.add_argument("--prompt")
    n.add_argument("--prompt-file")
    n.add_argument("--root")
    n.set_defaults(fn=cmd_new)
    c = sub.add_parser("check")
    c.add_argument("folder")
    c.set_defaults(fn=cmd_check)
    f = sub.add_parser("finalize")
    f.add_argument("folder")
    f.add_argument("-m", "--message")
    f.add_argument("--force", action="store_true")
    f.set_defaults(fn=cmd_finalize)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
