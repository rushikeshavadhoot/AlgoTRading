import asyncio
from playwright.async_api import async_playwright

async def run_scan():
    async with async_playwright() as p:
        browser = await p.firefox.launch(headless=True)
        context = await browser.new_context(accept_downloads=True)
        page = await context.new_page()

        await page.goto("https://chartink.com/screener/minervini-rushi-ema")
        print(f"Page title: {await page.title()}")

        # Wait for the download to start
        async with page.expect_download() as download_info:
            # Click the download button
            await page.get_by_text("Excel").click()

        download = await download_info.value

        # Save the download
        await download.save_as("minervini_scan.xlsx")
        print(f"Downloaded file: {download.suggested_filename}")

        await browser.close()

async def main():
    await run_scan()

if __name__ == "__main__":
    asyncio.run(main())
