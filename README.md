# AI skills, agents, prompts and automations by Sameer Mittimani

Also in this repo: [9 Claude Code agents](agents/), [8 question-led prompts](prompts/) for ChatGPT, Gemini or Claude, and [2 Python automations](automations/) shared for learning.

## Skills

Fourteen AI skills (for Claude) I built for my own work in auto finance, product management and a few hobbies. Each folder is one skill. Drop a folder into `~/.claude/skills/` (Claude Code) or zip it and upload it in claude.ai under Settings → Capabilities → Skills.

Fill in the `<placeholders>` in a skill before you use it. None of them ship with my personal details.

| Skill | What it does | Setup needed |
|---|---|---|
| [resume](resume/) | Tailored 2-page résumé PDF from a job description. Honest fit verdict, JD keyword matching, and checks for page count, forbidden phrases and AI-sounding words. Only uses facts from your master profile. | Fill `templates/master-profile.template.md` and `templates/profile.example.json`. Needs Python, `playwright`, `pymupdf`. |
| [linkedin](linkedin/) | LinkedIn hook writer for Indian professionals: mobile-length first lines, ₹/lakh/crore, calm tone, no negative or controversial headlines. | Fill "Who is writing". |
| [human](human/) | Writes in your own voice (personal, casual, professional) and strips AI-writing tells. | Fill Part 1 and your own phrases. |
| [sam](sam/) | The anti-AI-writing filter on its own, plus rules for sentence rhythm and word choice. | None. |
| [daily-auto-brief](daily-auto-brief/) | Morning news brief PDF for Indian auto finance: your company, OEM numbers, Vahan, NBFC and RBI news. Optional email draft (never sends). | Fill the Settings table. |
| [diary](diary/) | Turns scanned handwritten diary pages into clean markdown notes. | Set input and output folders. |
| [route](route/) | Picks where a task should go (Claude, Gemini, a local model, an agent runner) with a privacy check first. | Copy `ROUTING.example.md` to `ROUTING.md` and edit. |
| [coin-plan](coin-plan/) | Coin collection gap analysis and shopping lists from a Numista CSV export. | Fill the Collector profile. |
| [a5-coin](a5-coin/) | Print-ready A5 Filofax coin checklists (grayscale, 6-hole punch). | Carlito font installed. |
| [research-agent](research-agent/) | Deep web research that ends in a fact-checked markdown report: every claim logged with a dated source, a separate fact-check pass, saved as a local git folder. Works in Claude Code and other agents. | Python 3. Optional: set where reports are saved. |
| [mom-maker](mom-maker/) | One-page executive Minutes of Meeting from a transcript or Teams meeting: fixed 7-section format, decisions kept apart from maybes, owners and dates never invented, plus a covering email draft. | None. Works in Claude or Microsoft Copilot. |
| [vibe-check](vibe-check/) | Library-first coding check: use a library before writing custom code, justify every custom line, remove dead code, self-review, and pass the build before saying done. | None. |
| [prompt-tuner](prompt-tuner/) | Weekly AI scout for your prompt library: finds the past week's official AI news, prompting tips and proven use cases (with sources), writes a digest, then makes a few careful edits to your saved prompts, keeping old versions and a changelog. Best as a weekly scheduled task. | Fill the Setup table (library and digest folders, your fields). |
| [my-money](https://github.com/cercit/my-money-skill) | A private money app built on your own laptop around a passbook: one real balance, every payment in and out with its reason. Setup is an interview, so it builds only the parts you want (budget, card due dates, streaks, nudges, investments, credit score). Daily 6 AM update. Lives in its own repo. | Python 3. Windows or Mac, with Claude Code, Codex or Antigravity. See its HOW-TO-USE. |

## Which one do I need?

A few of these sit close together. The difference:

| If you want… | Use |
|---|---|
| A full PRD from an idea, notes or a transcript | **prd-writer** agent |
| One user story, a one-pager, or tidying a PRD you have | **product-doc** agent |
| Quick notes, decisions and action items from a meeting | **meeting-notes** agent |
| A formal one-page MoM for senior management, with a covering email | **mom-maker** skill |
| Only to strip AI-sounding phrases from a draft | **sam** |
| The same clean-up, plus writing in your own voice | **human** (includes everything in sam) |
| Just the first 1-3 lines of a LinkedIn post | **linkedin** skill |
| A whole LinkedIn post, carousel or profile text | **linkedin-post** agent |
| Gaps in a coin collection and what to buy next | **coin-plan** |
| A printable A5 checklist of a coin series | **a5-coin** |
| Printable pages of coin photos | **coin-image-grid-pdf** prompt |
| One product researched in depth | **product-teardown** prompt (the one behind my GTA VI series), or the **research-agent** skill to save a fact-checked report |
| Two companies compared side by side | **company-teardown-research** prompt |
| A weekly AI news round-up you paste into Gemini or ChatGPT | **weekly-ai-briefing** prompt |
| That round-up checked and used to update your own prompt library | **prompt-tuner** skill |
| Your own spending explained every morning, from your bank statements | **my-money** skill |

## Credits and licences

- **linkedin**: adapted from Distinctiva's free *LinkedIn Hook Writer* (distinctiva.io). The width model and mobile length rules are theirs; the tone rules, Indian context, hook styles and examples are mine.
- **human** and **sam**: the content, language, style and communication rules are adapted from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) guide, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). These two skills are shared under the same licence.
- **a5-coin**: uses the Carlito font (SIL Open Font License).
- Everything else: my own work.

Built with Claude.
