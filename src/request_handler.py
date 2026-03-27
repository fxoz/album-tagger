import time
import json
import base64
import zendriver as zd

from typing import Optional

from rich import print
from zendriver.core.connection import ProtocolException

TARGET_PATH = "pathfinder/v2/query"


async def on_response_received(
    event: zd.cdp.network.ResponseReceived, pending_responses: dict
):
    if TARGET_PATH in event.response.url:
        pending_responses[str(event.request_id)] = (
            event.request_id,
            event.response.url,
        )


async def on_loading_finished(
    event: zd.cdp.network.LoadingFinished, page, pending_responses: dict
) -> Optional[dict]:
    request_data = pending_responses.pop(str(event.request_id), None)
    if request_data is None:
        return

    request_id, request_url = request_data

    try:
        body, is_base64 = await page.send(
            zd.cdp.network.get_response_body(request_id=request_id)
        )
    except ProtocolException:  # expected, can be safely ignored
        return

    if is_base64:
        body = base64.b64decode(body).decode("utf-8", errors="replace")

    try:
        body = json.loads(body)
    except json.JSONDecodeError:
        return

    if not body.get("data"):
        return
    if not body["data"].get("albumUnion"):
        return
    if body["data"]["albumUnion"].get("merch"):
        return

    with open(f"logs/response-{time.time()}.json", "w", encoding="utf-8") as f:
        json.dump(body, f, indent=2, ensure_ascii=False)

    return body
