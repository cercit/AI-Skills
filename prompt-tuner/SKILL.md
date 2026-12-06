---
name: prompt-tuner
description: Weekly AI scout that keeps your prompt library up to date. Searches the past 7 days of official AI news (new models, prompting guides, proven use cases), writes a dated digest with a source for every item, then makes a few careful edits to your saved prompts, keeping the old version and a changelog line for each change. Use when the user says prompt tuner, weekly AI scout, update my prompt library, what's new in AI this week, or runs it as a weekly scheduled task.
---

# Prompt Tuner: weekly AI scout for your prompt library

Prompts go stale. Models change, providers publish new prompting advice, and people find use cases that work. This skill runs once a week, finds what changed, and improves your own prompt library a little at a time, with a record of every change.

It works best as a **scheduled task** in Claude Code (for example every Friday evening), but you can also run it by hand.

## Setup (fill in once)

| Setting | Your value | Example |
|---|---|---|
| Prompt library folder | `<prompt-library-folder>` | `notes/prompt-library/` (one prompt per `.md` file, plus a README with a table) |
| Digest folder | `<digest-folder>` | `notes/ai-weekly/` |
| Your fields, for use cases | `<your-fields>` | product management, finance, Excel and data work, writing, research |
| Companies to track | `<companies>` | Anthropic, OpenAI, Google, Meta, Mistral, DeepSeek, xAI |
| Weekly limit | `<max-edits>` edits, `<max-new>` new prompts | 3 edits, 2 new |
| Second-opinion model (optional) | `<second-model>` | Gemini with Google Search: paste the [weekly-ai-briefing](../prompts/weekly-ai-briefing.md) prompt there and save its answer in the digest folder |

## Ground rules

- Read only **public** web pages. Never sign in anywhere on the user's behalf; if a page needs a login, skip it and say so in the digest.
- Never put confidential work data, company figures or personal details into any file this skill writes.
- Never publish anything (GitHub, web, social). This skill only edits local files.
- If you are running unattended, do not stop to ask questions: finish, then leave a short note of what you did.

## Steps

### 1. Search the past 7 days
Use today's date for the window. Official sources first: the release notes, news pages and prompting docs of each company in `<companies>`. Then credible secondary sources: provider cookbooks and GitHub repos, Hugging Face trending, GitHub trending AI repos, reputable newsletters, and practitioners describing a use case **with a concrete result**.

Look for:
- (a) new models or versions and what changed (price too, if published);
- (b) new official prompting tips;
- (c) real use cases in `<your-fields>` with evidence.

Every item needs a source link. If you cannot verify something, label it "unverified" or drop it. Skip rumours and hype. Also check release notes for **model retirements** that would break any script or prompt in the library, and flag them.

### 2. Optional second opinion
If `<second-model>` is set and its answer is saved in the digest folder, read it, check each claim against a source, and merge it into the digest labelled "from <second-model>, verified" or "unverified".

### 3. Read the library and past digests
Read every prompt in `<prompt-library-folder>` and the earlier digests in `<digest-folder>`, so you do not repeat items or re-apply the same tip.

### 4. Write the digest
Save `<digest-folder>/YYYY-MM-DD-ai-weekly.md` with:
- **3-line summary** at the top;
- **New models and news:** item, why it matters for `<your-fields>`, source link;
- **Use cases worth copying:** what was done, the result, source link;
- **Official tips found:** provider, tip, link;
- **What I changed in your prompt library:** a list;
- **Suggestions:** up to 5 new prompts, tools or experiments, ranked by time saved, each with a one-line "how to try it".

### 5. Tune the library (be conservative)
- Edit an existing prompt **only** when a verified tip or use case clearly improves it. Before editing, copy the old version to `<prompt-library-folder>/_history/<filename>-YYYY-MM-DD.md`. Add a changelog line at the bottom of the edited prompt: date, what changed, source link. Keep the prompt's existing structure.
- Add a new prompt only when it is genuinely reusable. Use the same format as the others and add a row to the library README table.
- At most `<max-edits>` edits and `<max-new>` new prompts a week. If nothing meaningful was found, say so and change nothing.
- **Never delete a prompt.**

### 6. Log it
Append one line to `<digest-folder>/changelog.md`: date, number of prompts edited or added, the top headline.

### 7. Report
Finish with four short lines:
1. what this is (Prompt Tuner, date);
2. what was done (top 1–2 headlines, how many prompts changed, whether the second opinion was used);
3. what the user needs to do ("nothing" unless something truly needs them, plus the one thing most worth trying);
4. where the digest is.

## Writing style
Plain and specific. No hype words ("game-changer", "revolutionary", "delve", "landscape"). One line per item where possible. If a section has nothing new, write "nothing new" instead of filling it.

## Why it works
- **Small, reversible changes.** At most a few edits a week, each with the old copy saved, so a bad tip is easy to undo.
- **Sources or nothing.** Every change points to a dated source, so you can check it before trusting it.
- **Two models, one checker.** A second model with search finds more news; this skill checks it before anything reaches your library.
