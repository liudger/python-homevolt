"""Lightweight client for the Homevolt local REST API.

The API lives on the Homevolt ECU and requires local network access with basic auth
(`admin` / device password). This module provides synchronous and asynchronous
clients with a minimal set of helper methods for common endpoints.
"""

from __future__ import annotations

from typing import Any

import httpx

_DEFAULT_USERNAME = "admin"


class HomevoltClient:
    """Synchronous Homevolt API client.

    Parameters
    ----------
    host:
        Hostname or IP of the Homevolt device (e.g. ``homevolt-<deviceid>.local`` or ``192.168.1.50``).
    password:
        Device password (basic auth). Username is always ``admin``.
    use_https:
        Whether to use HTTPS. Defaults to HTTP because many devices ship without a valid cert.
    verify:
        TLS verification flag, passed to httpx. Set to False only if the device uses self-signed certs
        and you accept the risk.
    timeout:
        Request timeout in seconds.
    transport:
        Optional httpx transport for testing (e.g. httpx.MockTransport).
    """

    def __init__(
        self,
        *,
        host: str,
        password: str,
        use_https: bool = False,
        verify: bool | str | None = True,
        timeout: float = 10.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        scheme = "https" if use_https else "http"
        base_url = f"{scheme}://{host.rstrip('/')}"
        self._client = httpx.Client(
            base_url=base_url,
            auth=httpx.BasicAuth(_DEFAULT_USERNAME, password),
            timeout=timeout,
            verify=verify,
            transport=transport,
        )

    def close(self) -> None:
        """Close the underlying httpx client."""

        self._client.close()

    def __enter__(self) -> "HomevoltClient":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:  # type: ignore[override]
        self.close()

    def get_status(self) -> dict[str, Any]:
        """GET /status.json - basic device status."""

        return self._get_json("/status.json")

    def get_ems(self) -> dict[str, Any]:
        """GET /ems.json - battery/solar/grid status."""

        return self._get_json("/ems.json")

    def get_params(self) -> dict[str, Any]:
        """GET /params.json - list parameter values."""

        return self._get_json("/params.json")

    def set_param(self, key: str, value: Any) -> dict[str, Any]:
        """POST /params.json - set a parameter by key/value."""

        payload = {"k": key, "v": value}
        return self._post_json("/params.json", json=payload)

    def run_console(self, command: str) -> dict[str, Any]:
        """POST /console.json - execute a console command."""

        return self._post_json("/console.json", json={"cmd": command})

    def _get_json(self, path: str) -> dict[str, Any]:
        response = self._client.get(path)
        response.raise_for_status()
        return response.json()

    def _post_json(self, path: str, *, json: dict[str, Any] | None = None) -> dict[str, Any]:
        response = self._client.post(path, json=json)
        response.raise_for_status()
        return response.json()


class HomevoltAsyncClient:
    """Asynchronous Homevolt API client."""

    def __init__(
        self,
        *,
        host: str,
        password: str,
        use_https: bool = False,
        verify: bool | str | None = True,
        timeout: float = 10.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        scheme = "https" if use_https else "http"
        base_url = f"{scheme}://{host.rstrip('/')}"
        self._client = httpx.AsyncClient(
            base_url=base_url,
            auth=httpx.BasicAuth(_DEFAULT_USERNAME, password),
            timeout=timeout,
            verify=verify,
            transport=transport,
        )

    async def aclose(self) -> None:
        await self._client.aclose()

    async def __aenter__(self) -> "HomevoltAsyncClient":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:  # type: ignore[override]
        await self.aclose()

    async def get_status(self) -> dict[str, Any]:
        return await self._get_json("/status.json")

    async def get_ems(self) -> dict[str, Any]:
        return await self._get_json("/ems.json")

    async def get_params(self) -> dict[str, Any]:
        return await self._get_json("/params.json")

    async def set_param(self, key: str, value: Any) -> dict[str, Any]:
        payload = {"k": key, "v": value}
        return await self._post_json("/params.json", json=payload)

    async def run_console(self, command: str) -> dict[str, Any]:
        return await self._post_json("/console.json", json={"cmd": command})

    async def _get_json(self, path: str) -> dict[str, Any]:
        response = await self._client.get(path)
        response.raise_for_status()
        return response.json()

    async def _post_json(self, path: str, *, json: dict[str, Any] | None = None) -> dict[str, Any]:
        response = await self._client.post(path, json=json)
        response.raise_for_status()
        return response.json()
