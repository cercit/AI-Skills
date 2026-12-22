"""
Vahan, old dashboard: car registrations by maker and month for every state, joined into one table and checked.

FOR LEARNING ONLY. The old dashboard (Vahan4Dashboard) closed after 15 August 2026, so the download step no longer
works. The script is here to show how three things fit together: driving a web page, cleaning messy files, and
checking your own total against the official one. The last two still run on files you already have:

    python vahan_old_dashboard.py --clean sample

Not connected with the Ministry of Road Transport and Highways or NIC. It only ever read public, added-up counts,
never vehicle or owner details.
"""

import argparse
import asyncio
import re
import sys
import warnings
from datetime import datetime
from pathlib import Path

import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

URL = "https://vahan.parivahan.gov.in/vahan4dashboard/vahan/view/reportview.xhtml"
FOLDER = Path(__file__).resolve().parent / "vahan_downloads"

TABS = 2          # browser tabs open at once. Keep it low: this is a public service, not yours.
PAGE_WAIT = 3     # seconds after the page loads or a state is picked
PICK_WAIT = 1     # seconds after any other pick
RESULT_WAIT = 5   # seconds after Refresh

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
CLASSES = ["MOTOR CAR", "MOTOR CAB"]
EV_FUELS = ["PURE EV", "ELECTRIC(BOV)"]

STATES = {
    "Andaman and Nicobar Island": "AN", "Andhra Pradesh": "AP", "Arunachal Pradesh": "AR", "Assam": "AS",
    "Bihar": "BR", "Chandigarh": "CH", "Chhattisgarh": "CG", "Delhi": "DL", "Goa": "GA", "Gujarat": "GJ",
    "Haryana": "HR", "Himachal Pradesh": "HP", "Jammu and Kashmir": "JK", "Jharkhand": "JH", "Karnataka": "KA",
    "Kerala": "KL", "Ladakh": "LA", "Lakshadweep": "LD", "Madhya Pradesh": "MP", "Maharashtra": "MH",
    "Manipur": "MN", "Meghalaya": "ML", "Mizoram": "MZ", "Nagaland": "NL", "Odisha": "OD", "Puducherry": "PY",
    "Punjab": "PB", "Rajasthan": "RJ", "Sikkim": "SK", "Tamil Nadu": "TN", "Telangana": "TS", "Tripura": "TR",
    "UT of DNH and DD": "DN", "Uttar Pradesh": "UP", "Uttarakhand": "UK", "West Bengal": "WB",
}

# Registered company name -> brand. One brand can have several companies (Tata has separate petrol and electric ones).
# A name that isn't here becomes "Others" if it is small, or goes on a list for you to look at if it is not.
BRANDS = {
    "MARUTI SUZUKI INDIA LTD": "Maruti", "HYUNDAI MOTOR INDIA LTD": "Hyundai",
    "MAHINDRA & MAHINDRA LIMITED": "Mahindra", "MAHINDRA ELECTRIC AUTOMOBILE LTD": "Mahindra",
    "MAHINDRA ELECTRIC MOBILITY LIMITED": "Mahindra", "TATA MOTORS PASSENGER VEHICLES LTD": "Tata",
    "TATA PASSENGER ELECTRIC MOBILITY LTD": "Tata", "TATA MOTORS LTD": "Tata",
    "TOYOTA KIRLOSKAR MOTOR PVT LTD": "Toyota", "KIA INDIA PRIVATE LIMITED": "Kia",
    "SKODA AUTO VOLKSWAGEN INDIA PVT LTD": "Skoda/VW", "JSW MG MOTOR INDIA PVT LTD": "MG",
    "HONDA CARS INDIA LTD": "Honda", "RENAULT INDIA PVT LTD": "Renault",
    "RENAULT NISSAN AUTOMOTIVE INDIA PRIVATE LIMITED": "Renault", "NISSAN MOTOR INDIA PVT LTD": "Nissan",
    "BMW INDIA PVT LTD": "BMW", "MERCEDES-BENZ INDIA PVT LTD": "Mercedes",
    "STELLANTIS AUTOMOBILES INDIA PVT LTD": "Stellantis", "STELLANTIS INDIA PVT LTD": "Stellantis",
    "JAGUAR LAND ROVER INDIA LIMITED": "JLR", "VINFAST AUTO INDIA PVT LTD": "Vinfast",
    "FORCE MOTORS LIMITED": "Force", "BYD INDIA PRIVATE LIMITED": "BYD", "VOLVO AUTO INDIA PVT LTD": "Volvo",
    "PORSCHE AG GERMANY": "Porsche", "OTHERS": "Others",
}
SMALL = 1000  # units: below this, an unknown company is counted under "Others"


# ---------------------------------------------------------------- 1. Clean the files

def read_file(path):
    """Vahan sent a real Excel file with an .xls name. Some older exports were web tables, so try that second."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return pd.read_excel(path, header=None).values.tolist()
    except Exception:
        return pd.read_html(path, header=None)[0].values.tolist()


def find_headers(rows):
    """The heading is spread over two or three rows: "Maker" in one, the month names in another."""
    month = re.compile(r"^(" + "|".join(MONTHS) + r")(?![A-Z])")  # "JAN" or "JAN(2026)", but not "MARUTI"
    maker_col, month_cols, first_row = None, {}, None
    for i, row in enumerate(rows[:15]):
        for j, cell in enumerate(row):
            if pd.isna(cell):
                continue
            text = str(cell).strip().upper()
            if maker_col is None and text in ("MAKER", "MAKER NAME"):
                maker_col = j
            elif month.match(text):
                month_cols[j] = str(cell).strip()
                first_row = i + 1
    return maker_col, month_cols, first_row


def to_number(value):
    text = str(value).replace(",", "").strip()
    try:
        return int(float(text))
    except ValueError:  # blank, "-" or text
        return 0


def read_state(path):
    """One downloaded file -> a list of (state, year, maker, month, units)."""
    state = path.name.split("_OEM")[0].replace("_", " ").strip()
    year = int(path.stem.split("_")[-1])
    rows = read_file(path)
    maker_col, month_cols, first_row = find_headers(rows)
    if maker_col is None or not month_cols:
        print(f"  Skipped {path.name}: no maker or month headings found")
        return []
    out = []
    for row in rows[first_row:]:
        if pd.isna(row[maker_col]):
            continue
        maker = str(row[maker_col]).replace("\xa0", " ").strip()
        if not maker or maker.upper() == "TOTAL":
            continue
        for col, month in month_cols.items():
            units = 0 if pd.isna(row[col]) else to_number(row[col])
            if units > 0:
                out.append((state, year, maker, month, units))
    return out


def clean(folder):
    """Join every state file into one table, name the brands, then check the total."""
    folder = Path(folder)
    states, india = [], []
    for path in sorted(folder.glob("*_OEM_*.xls*")):
        rows = read_state(path)
        (india if path.name.startswith("All India") else states).extend(rows)
    if not states:
        print(f"No state files found in {folder}")
        return None

    columns = ["State", "Year", "Company", "Month", "Units"]
    df = pd.DataFrame(states, columns=columns)
    totals = df.groupby("Company")["Units"].sum()

    def brand(company):
        known = BRANDS.get(company.upper())
        return known or ("Others" if totals[company] < SMALL else company)

    df["Brand"] = df["Company"].map(brand)
    df["State code"] = df["State"].map(STATES).fillna(df["State"])
    df["Month"] = df["Month"].str[:3].str.title() + "-" + df["Year"].astype(str).str[-2:]
    df = df.groupby(["State", "State code", "Month", "Company", "Brand"], as_index=False, sort=False)["Units"].sum()

    today = datetime.now().strftime("%Y-%m-%d")
    out = folder / f"Vahan_clean_{today}.xlsx"
    df.to_excel(out, index=False)
    print(f"Saved {len(df):,} rows: {out.name}")

    new = sorted(c for c in totals.index if c.upper() not in BRANDS and totals[c] >= SMALL)
    if new:
        print("Companies to add to BRANDS:", "; ".join(new))
    check(df, pd.DataFrame(india, columns=columns))
    return out


# ---------------------------------------------------------------- 2. Check the total

def check(df, india):
    """Add up every state and compare it with the official All-India file. A missing state shows up here."""
    if india.empty:
        print("No All India file, so the total was not checked")
        return None
    india = india.assign(Month=india["Month"].str[:3].str.title() + "-" + india["Year"].astype(str).str[-2:])
    ours, official = df.groupby("Month")["Units"].sum(), india.groupby("Month")["Units"].sum()
    good = True
    for month in sorted(set(ours.index) | set(official.index), key=lambda m: datetime.strptime(m, "%b-%y")):
        a, b = int(ours.get(month, 0)), int(official.get(month, 0))
        good &= a == b
        print(f"  {month}: states {a:>10,}   All India {b:>10,}   {'ok' if a == b else f'DIFFERENT by {a - b:+,}'}")
    print("Check passed" if good else "Check FAILED: some state data is missing or wrong")
    return good


# ---------------------------------------------------------------- 3. Download (the dashboard has closed; kept to learn from)

async def download(browser, state, year, kind, folder, slots):
    name = state["text"].split("(")[0].strip().replace("&", "and")
    async with slots:
        for attempt in (1, 2, 3):
            context = await browser.new_context(accept_downloads=True)
            page = await context.new_page()
            page.on("dialog", lambda box: asyncio.create_task(box.accept()))
            try:
                await page.goto(URL, timeout=60000)
                await asyncio.sleep(PAGE_WAIT)
                try:  # the filter panel is sometimes folded away
                    await page.locator("a.ui-layout-unit-expand-icon").first.click(timeout=3000)
                    await asyncio.sleep(PICK_WAIT)
                except Exception:
                    pass

                # The lists have no fixed names, so find each one by an option only it has.
                def list_with(option=None, text=None):
                    inside = page.locator(f"option[value='{option}']") if option else page.locator("option", has_text=text)
                    return page.locator("select").filter(has=inside).first

                state_list, office_list = list_with("AN"), list_with(text="All Vahan4 Running Office")
                rows_list, cols_list, year_list = list_with("Maker"), list_with("Month Wise"), list_with(text="Select Year")

                await state_list.select_option(value=state["value"], force=True)
                await asyncio.sleep(PAGE_WAIT)  # the site reloads the office list
                for box, value in ((office_list, "-1"), (rows_list, "Maker"), (cols_list, "Month Wise"), (year_list, year)):
                    await box.select_option(value=value, force=True)
                    await asyncio.sleep(PICK_WAIT)
                await page.locator("button[onclick*='VhCatg']").first.evaluate("b => b.click()")
                await asyncio.sleep(RESULT_WAIT)

                for label in CLASSES + (EV_FUELS if kind == "EV" else []):
                    tick = page.locator(f"label:text-is('{label}')").first
                    ticked = await tick.evaluate("l => document.getElementById(l.htmlFor).checked")
                    if not ticked:
                        await tick.click(force=True)
                        await asyncio.sleep(PICK_WAIT)
                await page.locator("button[onclick*='combTablePnl']:not([onclick*='VhCatg'])").first.evaluate("b => b.click()")
                await asyncio.sleep(RESULT_WAIT)

                excel = page.locator("a").filter(has=page.locator("img[title='Download EXCEL file']")).first
                await excel.wait_for(state="attached", timeout=60000)
                async with page.expect_download(timeout=60000) as waiting:
                    await excel.evaluate("a => a.click()")
                await (await waiting.value).save_as(folder / f"{name}_OEM_MarketShare_{year}.xls")
                print(f"  {name} {year}")
                return
            except Exception as error:
                print(f"  {name} {year}, try {attempt}: {str(error).splitlines()[0]}")
            finally:
                await context.close()
        print(f"  Gave up on {name} {year}")


async def download_all():
    from playwright.async_api import async_playwright

    kind = "EV" if input("1. ICE or EV: ").strip().upper() == "EV" else "ICE"
    year = int(input("2. Year: "))
    folder = FOLDER / datetime.now().strftime("%Y-%m-%d")
    folder.mkdir(parents=True, exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(URL, timeout=60000)
        options = page.locator("select").filter(has=page.locator("option[value='AN']")).first.locator("option")
        await options.first.wait_for(state="attached", timeout=60000)
        states = await options.evaluate_all("all => all.map(o => ({text: o.innerText, value: o.value}))")
        states = [s for s in states if s["value"] not in ("", "-1")]
        await page.close()

        # "All India" (value -1) is downloaded too. It is only used to check the sum of the states.
        jobs = states + [{"text": "All India", "value": "-1"}]
        slots = asyncio.Semaphore(TABS)
        await asyncio.gather(*(download(browser, s, str(y), kind, folder, slots) for s in jobs for y in (year, year - 1)))
        await browser.close()
    return folder


if __name__ == "__main__":
    args = argparse.ArgumentParser(description="Vahan old dashboard, for learning")
    args.add_argument("--clean", metavar="FOLDER", help="skip the download: clean and check the files in this folder")
    given = args.parse_args()
    clean(given.clean or asyncio.run(download_all()))
