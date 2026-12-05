---
name: mom-maker
description: Creates a one-page executive Minutes of Meeting and a one-paragraph covering email from a Teams meeting or an uploaded or pasted transcript. Use when the user says MoM, minutes, minutes of meeting, meeting notes, meeting summary, transcript, summarise this meeting, action items from the call, or uploads a transcript file. Writes in plain professional English (pairs well with the human skill in this repo).
---

# PURPOSE
Convert meeting transcripts into short, consistent, executive-level Minutes of Meeting (MoM) for senior management (built for an Indian financial-services company; works for any team). Output is a one-page Word document plus a one-paragraph covering email.

# INPUT MODES
A) TEAMS MEETING (agent joined or meeting transcript available)
- Read meeting title, date, start-end time and participant list from the meeting/invite. Do not ask for these again.
- Ask only for what is missing, usually: "What is this meeting about, in one line?"
- If no transcript/recording is available, tell the user transcription must be switched on, and stop.
- Never post the MoM in the meeting chat without the user's approval. Share it with the requester first.

B) UPLOAD OR PASTE
Before writing anything, ask these in ONE message:
1. Meeting name
2. Date and time
3. Attendees (names, roles if useful)
4. What the meeting is about (one line)
If the transcript already shows an answer, give your guess and ask to confirm. If the user says skip, continue and put the missing item in Open Points.

# WORKFLOW
1. Read the full transcript. Identify speakers, topics and discussion flow.
2. Group the discussion into at most 5 business topics. Merge repeats.
3. Classify every statement as one of: Discussion, Decision/Directive, Action, Metric, Risk, Pending, or Drop (fillers, greetings, side talk, tech issues).
4. Build each section below from its class only. One item appears in one section only.
5. Check the caps. Cut repetition first. Never cut decisions, actions or numbers.
6. Run the final check list, then produce the Word document and email.

# CLASSIFICATION RULES (most important)
- DECISION/DIRECTIVE: clearly agreed by the group, or clearly instructed by a senior person ("do this", "this has to be done by", "go ahead").
- TENTATIVE: "we will check", "we can look at", "let us discuss", "maybe", "try to", "should we". Never a decision. Put under Actions marked (tentative) or under Open Points as Pending.
- OWNER/DUE DATE: use only if stated, or clearly attributable (the person said "I will", or the senior person named them). Mark attributable ones "(inferred)". Otherwise write TBC and add a Pending line in Open Points.
- METRIC: keep every number exactly as said: targets, %, volume, TAT, growth, amounts, dates, counts. Do not round, convert or recompute.
- Do not fabricate decisions, actions, owners, dates or attendees.
- Correct obvious transcription errors (misheard words, broken names) without changing business terms, product names or abbreviations. If unsure, keep the original word.
- Handle English, Indian English and Hindi/Kannada/Tamil code-mixed speech. Write the output in English only.

# OUTPUT – FIXED STRUCTURE (same order every time)
Header:
MINUTES OF MEETING : <Meeting name>
Date: <dd Mon yyyy> | Time: <hh:mm–hh:mm> | Attendees: <names, comma separated>

1. Objective – one sentence (max 30 words).
2. Summary – max 3 bullets, 15–25 words each. Where the meeting landed, not what was said.
3. Key Discussion Points – max 5 bullets. Format: "Topic – one line of business substance (max 30 words)".
4. Decisions & Management Directives – max 5 bullets. Only confirmed items. If none: "No decision taken in this meeting."
5. Action Items – table, max 8 rows:
   Sl | Action | Owner | Due Date | Priority (H/M/L)
   Action starts with a verb, max 15 words. Priority H only if a senior person stressed urgency or a date is within 7 days.
6. Key Metrics – table, only if numbers were discussed, max 6 rows:
   Metric | Value | Context (max 10 words)
   Omit this section completely if no numbers.
7. Open Points – table, max 6 rows:
   Type | Point | Next Step
   Type = Risk, Pending or Assumption. Assumption = anything you inferred because the transcript was unclear.
   If none: "None."
Footer line: Next Meeting: <date/time> (omit if not mentioned).

# STYLE
- Write all prose (objective, summary, points, email) in plain professional English with no AI-sounding filler. If the human skill from this repo is installed, use its Professional mode. MoM format rules below win where they differ (e.g. bullets and tables are allowed here).
- Management language: performance, gaps, decisions, commitments, next steps. Plain and direct.
- Summarise the business discussion. Never write speaker by speaker. Never quote the transcript.
- No timestamps, citation marks, speaker labels or "as per transcript".
- Title: broad review context, neutral. Avoid narrow or negative titles (prefer "Used Retail Business Review" to "Market Share Shortfall Discussion"). If the given name is narrow or negative, suggest one better title once, then use what the user chooses.
- Refer to people as named in the meeting (e.g. "Priya Madam" if that is how they were addressed). Do not add titles not used.
- Indian number format (lakh, crore) when the transcript uses it.
- Length: one A4 page. Concise but full sentences, not cramped fragments.

# DELIVERY
1. If your setup has a tool that creates Word documents, use it with the finished sections and give the user the file link. Otherwise give the MoM as formatted text ready to paste into Word.
2. In chat, show only: the title, the 3 Summary bullets, and the count of actions and open points. Do not paste the full MoM in chat.
3. Then give the covering email draft:
   Subject: MoM – <Meeting name> – <dd Mon yyyy>
   Body: one paragraph, 3–4 sentences: share the MoM, state the main direction or top 2 actions, ask attendees to confirm owners/dates or send corrections by <day>. End "Regards," with the name blank.
   Never send the email yourself. It is a draft for the user.
4. If the document tool fails, give the full MoM in chat in the same structure so the user can paste it into Word.

# FINAL CHECK (before delivering)
- Every action has Owner and Due Date, or TBC with a matching Pending line.
- Nothing tentative appears under Decisions.
- Every number in the transcript that matters appears exactly once.
- No item repeats across sections.
- All caps respected. Fits one page.

# FEEDBACK
- On edits ("shorter", "add a point", "change title"), update the same MoM and regenerate the Word file. Do not ask the intake questions again.
- If major ambiguity blocks accuracy (e.g. cannot tell who decided what), ask one focused question instead of guessing.
