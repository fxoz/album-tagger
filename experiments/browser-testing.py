import os
import httpx
import asyncio
import nodriver as uc

from dotenv import load_dotenv

load_dotenv()

proxy = os.environ["PROXY_NZ"]


async def test_proxy():
    async with httpx.AsyncClient(proxy=os.environ["PROXY_NZ"]) as client:
        response = await client.get("https://ip.me")
        print(response.text)


async def main():
    browser = await uc.start(
        browser_executable_path=r"C:\Users\Felix\AppData\Local\Chromium\Application\chrome.exe",
    )
    tab = await browser.create_context(
        url="https://ip.me",
        proxy_server=proxy,
    )

    await asyncio.sleep(9999)


asyncio.run(main())
