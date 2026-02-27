import asyncio
from playwright.async_api import async_playwright
import re

async def scrape_tables():
    base_url = "https://sanand0.github.io/tdsdata/js_table/?seed="
    total_sum = 0

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        for seed in range(74, 84):
            url = f"{base_url}{seed}"
            print(f"Visiting {url}...")
            try:
                await page.goto(url, wait_until="networkidle", timeout=15000)
                try:
                    await page.wait_for_selector("table", timeout=5000)
                except Exception:
                    pass

                tables = await page.query_selector_all("table")
                page_sum = 0
                for table in tables:
                    cells = await table.query_selector_all("td, th")
                    for cell in cells:
                        cell_text = await cell.inner_text()
                        numbers = re.findall(r'-?\d+\.?\d*', cell_text)
                        for num_str in numbers:
                            try:
                                page_sum += float(num_str)
                            except ValueError:
                                pass
                print(f"  Sum for seed {seed}: {page_sum}")
                total_sum += page_sum
            except Exception as e:
                print(f"  Error on {url}: {e}")

        final_ans = int(total_sum) if total_sum == int(total_sum) else total_sum
        print(f"\nTOTAL SUM: {final_ans}")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(scrape_tables())
