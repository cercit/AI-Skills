# Automations

Four small tools. Two are about cutting and searching text for an AI helper, two about public vehicle data. **They are shared for learning.**

| Tool | What it does | What you need |
|---|---|---|
| [text_cutter.py](text_cutter.py) | Cuts documents into pieces for a RAG helper in three ways, counts sentences cut in half, and tests the pieces with your own questions | Python. Nothing to install |
| [rag_in_browser.html](rag_in_browser.html) | The same as a page with sliders. Paste a text, change the size, ask a question, and see which pieces an AI would get | A browser. Double-click the file |
| [vahan_old_dashboard.py](vahan_old_dashboard.py) | Joins car registrations by maker and month, and checks the total against the official one | Its download stopped when the old dashboard closed in August 2026. The clean-up still runs on the sample files |
| [vahan_new_portal.py](vahan_new_portal.py) | Fills in the new portal's report form and saves one Excel file a month. You type the CAPTCHA | Written in September 2026. The portal may have changed since |

## Cut and search text (RAG)

RAG means: find the right pieces of your own papers, then let the AI answer from them. Most people choose the AI first. But if a rule was cut in half, no AI can put it right.

```
python text_cutter.py sample/leave_policy.md --size 300 --overlap 30 --compare "How many sick days do I get?" "Can a father take leave?"
```

With this made-up policy, **fixed size** brings the wrong piece for both questions, and cuts 3 of 4 pieces in the middle of a sentence. **Natural breaks** brings the right one for both.

- **Three ways:** fixed size, natural breaks (headings, paragraphs, sentences), and small pieces to search with the whole section to give.
- **Two ways to search, in the browser:** by words, or by meaning. Meaning downloads a small open model (gte-small, 34 MB) once. After that it runs on your computer.
- **Your text isn't sent anywhere.** Neither tool writes answers. The page builds the prompt, and you paste it into the AI you like.
- **What it can't do:** a search by meaning always finds *something*, also for a question your papers don't answer. So the prompt tells the AI to say "I couldn't find this".

---

## Vahan scripts: please read first

- **For learning.** Not connected with the Ministry of Road Transport and Highways or NIC, and not an official tool.
- **Public totals only.** No vehicle, owner or company-internal data.
- **You solve every CAPTCHA yourself.** Please don't add anything that solves or skips it.
- **Go slowly, and check the portal's own terms before you use it.** It is a public service.
- **Compare the result with the portal** before you rely on a number.

New to the portal? My [plain-language guide](https://github.com/cercit/vahan-portal-guide) explains every filter.

## Vahan: try it in two minutes

The Vahan files in `sample/` are made up, so you can see the clean-up and the check without downloading anything.

```
pip install pandas openpyxl
python vahan_old_dashboard.py --clean sample
```

You should see three months marked `ok` and "Check passed". Delete one state's file and run it again: the check fails and shows how many cars are missing.

For the new portal you also need a browser to drive:

```
pip install playwright
playwright install chromium
python vahan_new_portal.py
```

## What I learned building them

- **Test the pieces before the AI.** Three questions show more than any setting.
- **Check your total against the official one.** One missing state looks like a normal table until you add it up.
- **One brand can be several companies.** Tata registers petrol and electric cars under different names.
- **A script breaks when the site changes.** The old dashboard closed in August 2026, and the download step went with it.
