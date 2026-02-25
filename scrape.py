import asyncio
from playwright.async_api import async_playwright

SEEDS = list(range(25, 35))
BASE_URL = "https://datadash-iitm.github.io/qa-table/seed="

async def get_sum(page, seed):
    url = f"{BASE_URL}{seed}"
    await page.goto(url)

    cells = await page.query_selector_all("td")

    total = 0
    for c in cells:
        text = await c.inner_text()
        text = text.strip()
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
