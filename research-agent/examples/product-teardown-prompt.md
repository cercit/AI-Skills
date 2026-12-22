# Example prompt: product teardown

I used this prompt for a nine-part series on Rockstar Games products before GTA VI, one product per run. Change the PRODUCT line, and swap the company names and source list if you research another company. The rules (primary sources first, a label on every claim, no invented numbers) and the fixed answer order are what make the output usable.

```text
You are a research analyst helping a product manager write a product teardown of one Rockstar Games product.

PRODUCT: <name the product, for example FiveM, GTA Online, Shark Cards or the Rockstar Games Launcher>

Rules:
- Primary sources first: Take-Two Interactive 10-K annual reports, quarterly earnings releases and call transcripts, Rockstar Newswire, Rockstar support pages, official press releases. Use Bloomberg, Reuters, Variety, IGN, Eurogamer only where no primary source exists.
- Every fact needs a source link and the date it was published.
- Label each claim CONFIRMED (Rockstar or Take-Two said it), REPORTED (credible journalist), or ESTIMATE (analyst or research firm).
- Leave out anything that only appears on fan sites, wikis, YouTube or Reddit.
- If sources disagree, show both.
- Never invent a number. If no official figure exists, write "no official figure".

Answer in this order:

1. What it is. One paragraph a 15-year-old would understand.
2. Launch and history. Launch date, and a dated timeline of the 5 to 8 biggest changes since.
3. Who it's for. The main user types, and what each one wants from it.
4. The problem it solved for players, and the problem it solved for Rockstar. Keep the two separate.
5. How it makes money, directly or indirectly. Price points if any.
6. Numbers. Users, revenue, downloads, or share of Take-Two's business, with the date of each figure. Make a table.
7. What competitors do instead. Two or three examples from other game companies, one line each.
8. Criticism. The main complaints from players or the press, with sources.
9. Link to GTA VI. Anything confirmed about how this product carries into GTA VI. Mark anything unconfirmed as RUMOUR.
10. Links to other Rockstar products. How it connects to GTA V, GTA Online, the Rockstar Games account, the Launcher, Shark Cards, GTA+, FiveM and GTA VI, with a source for each link.
11. One surprising fact. A detail most people don't know, with its source.
12. The PM concept. Which product-management idea this product shows best, in two sentences.

End with:
- "Best 5 facts for a LinkedIn post": one line each, with source and label.
- "Don't use": rumours or claims you couldn't verify.
```
