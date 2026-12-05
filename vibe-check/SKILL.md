---
name: vibe-check
description: Library-first coding check for AI-written code. Before and after writing code, check whether the standard library or a common package already does the job, justify any custom code in one line, remove dead code, self-review in three lines, and make the build pass before saying done. Use when the user says vibe-check, check library first, is this line needed, can a library do this, justify custom code, or self-review before commit.
---

# Vibe-Check: library-first coding

AI coding tools happily write 40 lines that one import would replace. This skill makes the agent prove every line earns its place before it reports a task as done. Works in Claude Code, Codex and similar agents.

## Mandatory checks (in order, do not skip)

1. **Library check.** Does the standard library (Python: `csv`, `json`, `re`, `pathlib`, `collections`; JS: built-ins) or a common package already used in the project (for example `pandas`, `requests`, `pydantic`, `zod`, a date library, a charting library) cover at least 70% of the need? Then use it.
2. **Justify custom code.** If no library fits, or the data shape needs a custom mapping, add a one-line `# reason: ...` (or `// reason: ...`) comment saying why.
3. **Import over implement.** Prefer importing and wrapping an existing function, from a package or from the project itself, over re-implementing a formula or a mapping. Search the codebase for an existing helper first.
4. **Dead code scan.** After writing, remove unused imports, variables and functions, or justify them with a `reason:` comment.
5. **Self-review in three lines** before finishing:
   - (a) the library chosen or rejected, by name;
   - (b) one risk in any custom part that remains;
   - (c) one simpler alternative you considered.
6. **Build verification.** Install any new package, run the project's build or test command, and confirm it passes before reporting done.
7. **Stay in scope.** Don't edit files the task says not to touch, don't change styling unless asked, and don't commit without the user's review.

## How the user can steer it

- "Just check and tell me": read-only. Report findings, make no edits.
- "Confirm then start": list the numbered steps and ask before each one.
- Otherwise apply these rules on every coding task, even when the user doesn't mention them.

## Using it outside Claude Code

Paste the "Mandatory checks" section into the agent's rules file (for example `AGENTS.md` for Codex, or `.cursor/rules/` for Cursor), or start a one-shot run with: "Implement <task>. Follow the vibe-check rules: confirm the library choice, justify custom code, self-review, verify the build."
