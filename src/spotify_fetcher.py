import asyncio
import zendriver as zd

from rich import print

import request_handler

TARGET_PATH = "pathfinder/v2/query"


async def fetch_album_spotify(url: str) -> dict:
    browser = await zd.start()
    page = await browser.get("about:blank")

    pending_responses: dict[str, tuple[object, str]] = {}
    shutdown_requested = asyncio.Event()
    body = None

    async def response_handler(event: zd.cdp.network.ResponseReceived):
        await request_handler.on_response_received(event, pending_responses)

    async def finished_handler(event: zd.cdp.network.LoadingFinished):
        nonlocal body
        body = await request_handler.on_loading_finished(event, page, pending_responses)
        if body:
            shutdown_requested.set()

    page.add_handler(zd.cdp.network.ResponseReceived, response_handler)
    page.add_handler(zd.cdp.network.LoadingFinished, finished_handler)

    await page.get(url)
    try:
        await asyncio.wait_for(shutdown_requested.wait(), timeout=10)
        print("[green]Successfully fetched album data from Spotify.[/green]")
    except asyncio.TimeoutError:
        print(
            "[red]Error: Timout while waiting for Spotify response. Make sure the URL is correct and try again.[/red]"
        )
        raise TimeoutError("Timeout while waiting for Spotify response.")
    finally:
        await browser.stop()

    return body
