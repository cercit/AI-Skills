"""
Vahan, new portal: car registrations by maker and state, saved as one Excel file a month.

FOR LEARNING ONLY. It fills in the report form so you don't have to click through it every month. You stay in charge:
the browser is visible, and you read and type the CAPTCHA yourself for every file. The script does not read, solve or
skip it, and please don't add anything that does.

Not connected with the Ministry of Road Transport and Highways or NIC. Check the portal's own terms before you use it,
and go slowly: it is a public service. Written in September 2026; the portal may have changed since.
"""

import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

URL = "https://analytics.parivahan.gov.in/analytics/vahanpublicreport?lang=en"
FOLDER = Path(__file__).resolve().parent / "vahan_downloads"
CLASSES = ["Motor Car", "Motor Cab"]


def months(first, last):
    """'0425', '0625' -> [('1 Apr 2025', 'CARS_Apr25'), ('1 May 2025', 'CARS_May25'), ('1 Jun 2025', 'CARS_Jun25')]"""
    month, end = datetime.strptime(first, "%m%y"), datetime.strptime(last, "%m%y")
    out = []
    while month <= end:
        out.append((f"1 {month:%b %Y}", f"CARS_{month:%b%y}"))
        month = (month + timedelta(days=32)).replace(day=1)
    return out


def set_and_tell(page, field, value):
    """Set a field and tell the page about it. The page listens in two ways (jQuery and plain), so use both."""
    page.evaluate(
        """([id, value]) => {
            const el = document.getElementById(id);
            el.value = value;
            $(el).trigger('change');
            el.dispatchEvent(new Event('change', {bubbles: true}));
        }""",
        [field, value],
    )


def pick_classes(page):
    """Vehicle class is a search-and-tick list, the ninth one on the page."""
    box = page.locator(".multiselect-dropdown").nth(8)
    box.click()
    time.sleep(0.5)
    for name in CLASSES:
        box.locator("input.multiselect-dropdown-search").fill(name)
        time.sleep(0.5)
        box.locator(f"label:has-text('{name}')").first.click()
        time.sleep(0.3)
    page.locator("#yAxis").click()  # a click elsewhere closes the list
    time.sleep(0.3)


def download_month(page, first_day, name):
    """Fill in the form, wait for you to type the CAPTCHA, then save the file. Returns False if you type q."""
    page.locator("#reportType").select_option("9")  # 9 = "1 Month Flexible"
    time.sleep(2)
    set_and_tell(page, "fromDate", first_day)       # the page works out the end date itself
    time.sleep(2)
    print(f"\n{name}: {page.locator('#fromDate').input_value()} to {page.locator('#toDate').input_value()}")

    page.locator("#yAxis").select_option("vehicleMakerName")
    set_and_tell(page, "yAxis", "vehicleMakerName")
    time.sleep(3)
    # The column list is filled by the page after the row is picked. Sometimes it stays empty, so add the one we need.
    if page.locator("#xAxis option").count() <= 1:
        page.evaluate("document.getElementById('xAxis').add(new Option('State Wise', 'stateCode'))")
    page.locator("#xAxis").select_option("stateCode")
    page.evaluate("document.getElementById('xAxis_hidden').value = 'stateCode'")
    set_and_tell(page, "xAxis", "stateCode")
    time.sleep(0.5)
    pick_classes(page)

    typed = input("CAPTCHA (q to stop): ").strip()
    if typed.lower() == "q":
        return False
    page.locator("#externalCaptcha").fill(typed)
    page.locator("#applyTrigger").click()

    button = page.locator("#downloadMakerAllExcel")
    button.wait_for(state="visible", timeout=75000)
    time.sleep(3)
    with page.expect_download(timeout=120000) as waiting:
        button.click()
    target = FOLDER / f"{name}.xlsx"
    waiting.value.save_as(target)
    print(f"Saved {target.name}")
    return True


def main():
    from playwright.sync_api import sync_playwright

    jobs = months(input("1. First month (MMYY): ").strip(), input("2. Last month (MMYY): ").strip())
    FOLDER.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        for first_day, name in jobs:
            context = browser.new_context(accept_downloads=True)  # a fresh start gives a fresh CAPTCHA
            page = context.new_page()
            try:
                page.goto(URL, wait_until="networkidle", timeout=60000)
                time.sleep(3)
                if not download_month(page, first_day, name):
                    break
            except Exception as error:
                print(f"{name} did not download: {str(error).splitlines()[0]}")
            finally:
                context.close()
        browser.close()


if __name__ == "__main__":
    main()
