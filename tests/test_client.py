import asyncio

import httpx

from homevolt import HomevoltAsyncClient, HomevoltClient


def test_sync_status_request_includes_auth_header() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers.get("authorization", "").startswith("Basic ")
        assert request.url.path == "/status.json"
        return httpx.Response(200, json={"ok": True})

    transport = httpx.MockTransport(handler)

    client = HomevoltClient(host="homevolt-123.local", password="secret", transport=transport)
    try:
        payload = client.get_status()
    finally:
        client.close()

    assert payload == {"ok": True}


def test_sync_set_param_payload() -> None:
    captured_json: dict[str, str] | None = None

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal captured_json
        captured_json = request.json()
        return httpx.Response(200, json={"result": "ok"})

    transport = httpx.MockTransport(handler)

    client = HomevoltClient(host="192.168.1.5", password="pw", transport=transport)
    try:
        result = client.set_param("battery.min_soc", 20)
    finally:
        client.close()

    assert captured_json == {"k": "battery.min_soc", "v": 20}
    assert result == {"result": "ok"}


def test_async_ems_request(monkeypatch) -> None:
    async def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/ems.json"
        return httpx.Response(200, json={"ems": "ok"})

    transport = httpx.MockTransport(handler)

    async def run() -> None:
        async with HomevoltAsyncClient(
            host="hv.local", password="pw", transport=transport
        ) as client:
            payload = await client.get_ems()
            assert payload == {"ems": "ok"}

    asyncio.run(run())
