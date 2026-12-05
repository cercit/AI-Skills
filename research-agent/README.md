# Research Agent

Give it a research prompt. It searches the web, reads primary sources, logs every source and claim, runs a separate fact-check pass, writes `report.md` into a new local git folder, and tells you where it is.

Source of truth is this folder. Edit here, then run `python install.py` to refresh all three tools.

## Where results go

`~/Research/<yyyy-mm-dd>-<topic>/` by default (set `--root`, the `RESEARCH_HOME` variable, or `research_root` in `scripts/config.json` to change it)

Each folder holds: `report.md` (final), `00-brief.md` (your prompt), `01-plan.md`, `sources.md`, `claims.md`, `fact-check.md`, `notes/`, `README.md`. `Research\INDEX.md` lists every run. Each folder is a local git repo. It is never pushed anywhere.

To change the save location: `python install.py --root D:\SomeFolder`.

## How to run it

**Claude Code**

```
/research-agent <paste the whole prompt>
```

Runs inline in your session. It also exists as an agent named `research-agent` (`agent.md` in this folder, or built by `install.py`), but only use that when you ask for a delegated run (subagents cost more tokens).

**Antigravity (agy)**

```
use the research-agent skill for this: <paste the whole prompt>
```

**Hermes**

```
hermes -z "use the research-agent skill for this: <paste the whole prompt>"
```

For an overnight run, save the prompt as a file and point at it: `... for the prompt in C:\path\prompt.md`.

## What it does, in order

1. Scaffolds the folder and saves your prompt word for word.
2. Pulls out your rules (sources first, banned sources, labels, answer order) and plans queries per section.
3. Searches and reads pages. Logs each page in `sources.md`, each fact in `claims.md`.
4. Fact-check pass: re-opens sources for every number and date, checks units and periods, downgrades labels, lists conflicts and dropped claims.
5. `check` script blocks the finish if a claim has no label, source or date, if a claim is still pending, or if the report cites a URL that is not in `sources.md`.
6. Writes `report.md` in the order your prompt asked for, commits locally, replies with the folder path.

## Limits

- It needs a working web search and page-read tool in the host. If the host has none, it says so and stops.
- The mechanical check catches missing fields and unlogged URLs. It cannot tell whether a source really says what the claim says. That is the model's fact-check pass, so spot-check any number you plan to publish.
- Public web only. It stops if the prompt asks for confidential or internal figures.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The agent's instructions (portable skill format) |
| `scripts/new_research.py` | `new`, `check`, `finalize` commands (standard library only) |
| `install.py` | Copies the skill to Claude Code, Antigravity, Hermes and builds the Claude agent file |
| `examples/product-teardown-prompt.md` | Your FiveM teardown prompt, ready to paste |

Installed to:
- Claude Code: `~\.claude\skills\research-agent\` and `~\.claude\agents\research-agent.md`
- Antigravity: `~\.gemini\antigravity\skills\research-agent\`
- Hermes: `~\AppData\Local\hermes\skills\research\research-agent\`
