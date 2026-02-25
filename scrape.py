import asyncio
from playwright.async_api import async_playwright

SEEDS = list(range(25, 35))
BASE_URL = "https://sanand0.github.io/tdsdata/js_table/?seed="

async def get_sum(page, seed):
    url = f"{BASE_URL}{seed}"
    await page.goto(url)

    # WAIT until numbers appear inside table
    await page.wait_for_function("""
        () => {
            const tds = document.querySelectorAll("td");
            if (tds.length === 0) return false;
            return [...tds].some(td => td.innerText.trim().match(/^\\d+$/));
        }
    """)

    cells = await page.query_selector_all("td")

    total = 0
    for c in cells:
        text = (await c.inner_text()).strip()
        if text.isdigit():
            total += int(text)

    print(f"Seed {seed} sum =", total)
    return total

async def main():
    grand_total = 0

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        for seed in SEEDS:
            grand_total += await get_sum(page, seed)

        await browser.close()

    print("FINAL TOTAL =", grand_total)

asyncio.run(main())
