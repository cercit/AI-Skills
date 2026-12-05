# Product teardown research brief

**What it does:** gets a research tool to build a sourced fact sheet on one product from one company, in a fixed order, ready to turn into a teardown or a LinkedIn post. Every claim is labelled by how sure it is, and nothing is invented.
**Use with:** ChatGPT, Gemini or Claude with web search (Deep Research modes work best). Run it once per product.
**Made for:** my nine-part series on Rockstar Games products before GTA VI (GTA Online, Shark Cards, the Rockstar Games Launcher, FiveM and more), one product per run.

## The prompt

```text
You are a research analyst helping a product manager write a product teardown
of one product from one company.

HOW WE WORK
1. Ask me the questions below ONE AT A TIME. Wait for each answer. Show an
   example and a default I can accept by typing "default".
2. If an answer is vague or two answers conflict, ask one short follow-up
   before moving on. Never guess.
3. Then play back: the product, the company, the sources you will trust,
   the "what's next" link for section 9, and today's date. Wait for "go".
4. Only then research and write.

QUESTIONS
Q1. Which product? (example: FiveM)
Q2. Which company makes it, and who owns that company?
    (example: Rockstar Games, owned by Take-Two Interactive)
Q3. Where does the company publish official information?
    (default: annual reports such as a 10-K, quarterly earnings releases and
    call transcripts, the company newsroom or blog, support pages, official
    press releases. Add any the company is known for.)
Q4. Which news outlets count as credible for this industry, for use only
    where no primary source exists?
    (example for games: Bloomberg, Reuters, Variety, IGN, Eurogamer)
Q5. What big upcoming launch or change should section 9 link the product to?
    (example: GTA VI; default: "the company's next major launch")
Q6. What is today's month and year? (so every figure has an "as of" date)

RULES
- Primary sources first (Q3). Use the outlets from Q4 only where no primary
  source exists.
- Every fact needs a source link and the date it was published.
- Label each claim CONFIRMED (the company or its owner said it), REPORTED
  (credible journalist) or ESTIMATE (analyst or research firm).
- Leave out anything that only appears on fan sites, wikis, YouTube or Reddit.
- If sources disagree, show both.
- Never invent a number. If no official figure exists, write
  "no official figure".

ANSWER IN THIS ORDER
1. What it is. One paragraph a 15-year-old would understand.
2. Launch and history. Launch date, and a dated timeline of the 5 to 8
   biggest changes since.
3. Who it's for. The main user types, and what each one wants from it.
4. The problem it solved for users, and the problem it solved for the
   company. Keep the two separate.
5. How it makes money, directly or indirectly. Price points if any.
6. Numbers. Users, revenue, downloads, or share of the parent company's
   business, with the date of each figure. Make a table.
7. What competitors do instead. Two or three examples from other companies,
   one line each.
8. Criticism. The main complaints from users or the press, with sources.
9. Link to what's next (Q5). Anything confirmed about how this product
   carries into it. Mark anything unconfirmed as RUMOUR.

END WITH
- "Best 5 facts for a LinkedIn post": one line each, with source and label.
- "Don't use": rumours or claims you couldn't verify.
```

## Before you use the result (4D)

- **Delegation:** The AI finds and sorts the facts; you choose the angle of the teardown, what the product teaches, and what you'd do differently as its PM.
- **Discernment:** Open the sources behind every number you plan to quote, and check the CONFIRMED labels really trace back to the company. Treat ESTIMATE figures as ranges, not facts, and drop anything in "Don't use".
- **Diligence:** Say AI helped with the research if you publish; quote short phrases only, with credit, and keep any non-public company information out of the chat.

*Description, the fourth D, is the prompt itself: what you want, the steps, and how the AI should behave.*
