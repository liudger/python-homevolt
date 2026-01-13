# homevolt

Python client for the Tibber Homevolt local API (device-hosted REST). Provides small sync
and async clients around the documented endpoints at
[homevolt-local-api-doc](https://github.com/tibber/homevolt-local-api-doc).

## Features

- Basic auth support (`admin` + device password)
- Sync and async clients via httpx
- Helpers for common endpoints: `/status.json`, `/ems.json`, `/params.json`, `/console.json`
- Works against hostname (e.g. `homevolt-<deviceid>.local`) or LAN IP

## Quickstart

Prereqs: Python 3.11+, [uv](https://docs.astral.sh/uv/) installed.

```bash
uv venv
source .venv/bin/activate
uv sync
uv run python - <<'PY'
from homevolt import HomevoltClient

client = HomevoltClient(host="homevolt-1234.local", password="your-device-password")
print(client.get_status())
client.close()
PY
```

Async example:

```bash
uv run python - <<'PY'
import asyncio
from homevolt import HomevoltAsyncClient

async def main():
    async with HomevoltAsyncClient(host="192.168.1.50", password="your-device-password") as client:
        ems = await client.get_ems()
        print(ems)

asyncio.run(main())
PY
```

## Developing

- Install deps: `uv sync`
- Lint: `uv run ruff check .`
- Type-check: `uv run mypy .`
- Tests: `uv run pytest`

## API notes

- API must be enabled on the device (contact Tibber support).
- Auth: basic auth `admin` / `<password>`.
- Common endpoints:
  - `GET /status.json` – device status
  - `GET /ems.json` – battery/solar/grid status
  - `GET /params.json` – list parameters
  - `POST /params.json` with `{k, v}` – set parameter
  - `POST /console.json` with `{cmd}` – run console command
- Full docs and OpenAPI: [homevolt-local-api-doc](https://github.com/tibber/homevolt-local-api-doc)

## Next steps

- Add typed response models per API spec
- Add more endpoints (history, nodes, OTA, file upload)
- Ship CLI for quick polling and parameter writes
