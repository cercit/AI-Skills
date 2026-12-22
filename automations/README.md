# Automations

Two Python scripts that collect public vehicle-registration counts from Vahan, the Indian government's registration portal. **They are shared for learning and education only**: to show how driving a web page, cleaning messy files and checking a total fit together.

| Script | What it does | Does it run today? |
|---|---|---|
| [vahan_old_dashboard.py](vahan_old_dashboard.py) | Downloads car registrations by maker and month for every state, joins them into one table with brand names, then adds up the states and compares the total with the official All India file | The download doesn't: the old dashboard closed after 15 August 2026. The clean-up and the check do, on the sample files here |
| [vahan_new_portal.py](vahan_new_portal.py) | Fills in the new portal's report form and saves one Excel file a month. You type the CAPTCHA each time | Written in September 2026. The portal may have changed since |

## Please read first

- **For learning.** Not connected with the Ministry of Road Transport and Highways or NIC, and not an official tool.
- **Public totals only.** No vehicle, owner or company-internal data.
- **You solve every CAPTCHA yourself.** Please don't add anything that solves or skips it.
- **Go slowly, and check the portal's own terms before you use it.** It is a public service.
- **Compare the result with the portal** before you rely on a number.

New to the portal? My [plain-language guide](https://github.com/cercit/vahan-portal-guide) explains every filter.

## Try it in two minutes

The files in `sample/` are made up, so you can see the clean-up and the check without downloading anything.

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

- **Check your total against the official one.** One missing state looks like a normal table until you add it up.
- **One brand can be several companies.** Tata registers petrol and electric cars under different names.
- **A script breaks when the site changes.** The old dashboard closed in August 2026, and the download step went with it.
