import asyncio
import nodriver as zd

import httpx
from rich import print
from parsel import Selector


async def fetch(url: str):
    if len(url) == 22 and "/" not in url:
        url = f"https://open.spotify.com/prerelease/{url}"

    browser = await zd.start(
        browser_executable_path=r"C:\Users\Felix\AppData\Local\Chromium\Application\chrome.exe"
    )

    page = await browser.get("about:blank")
    await page.get(url)

    await page.wait_for('[data-testid="countdown"]')  # wait for countdown to load

    title = (await page.select("main .encore-text-headline-large")).text
    print(f"Title: {title}")
    artist = (await page.select('main [data-testid="creator-link"]')).text
    print(f"Artist: {artist}")
    project_type = (await page.select("main .encore-text-body-small")).text  # i.e. 'EP'

    for element in await page.select_all('[data-testid="countdown"] span'):
        if not element:
            print("No countdown element found.")
            continue
        text = element.text
        print(text)


async def get_ip_country() -> str:  # i.e. 'DE', 'NZ'
    async with httpx.AsyncClient() as client:
        response = await client.get("https://api.country.is/")
        response.raise_for_status()
        data = response.json()
        return data.get("country", "XX")


async def main():
    print(f"Your IP's country: {await get_ip_country()}")
    # await fetch("https://open.spotify.com/prerelease/4oikFkDXqMzj9pHobgK2GE")


asyncio.run(main())
