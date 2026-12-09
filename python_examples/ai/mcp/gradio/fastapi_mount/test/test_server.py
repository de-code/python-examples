import json
import threading
import time
from collections.abc import Iterator
from typing import Any

import httpx
import pytest
import uvicorn

from ..server import app


HEADERS = {"Accept": "application/json, text/event-stream"}


class ThreadedServer(uvicorn.Server):
    def install_signal_handlers(self) -> None:
        """Signal handlers only work on the main thread."""


@pytest.fixture(name="base_url", scope="module")
def _base_url() -> Iterator[str]:
    """
    A queued tool is called back over HTTP against the Gradio app,
    so this example needs a real server rather than `TestClient`.

    Port 0 lets the OS pick a free port, so parallel worktrees do
    not clash.
    """
    config = uvicorn.Config(
        app, host="127.0.0.1", port=0, log_level="warning"
    )
    server = ThreadedServer(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    deadline = time.monotonic() + 30
    while not server.started:
        assert thread.is_alive(), "server thread died on startup"
        assert time.monotonic() < deadline, "server did not start"
        time.sleep(0.05)
    port = server.servers[0].sockets[0].getsockname()[1]
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.should_exit = True
        thread.join(timeout=30)
        assert not thread.is_alive(), "server did not shut down"


def call(
    base_url: str, method: str, params: dict | None = None
) -> dict[str, Any]:
    body: dict[str, Any] = {
        "jsonrpc": "2.0", "id": 1, "method": method
    }
    if params is not None:
        body["params"] = params
    response = httpx.post(
        f"{base_url}/gradio_api/mcp/",
        json=body,
        headers=HEADERS,
        timeout=60
    )
    response.raise_for_status()
    for line in response.text.splitlines():
        if line.startswith("data:"):
            return json.loads(line[5:])["result"]
    raise AssertionError(f"no data in: {response.text!r}")


class TestMcpEndpoint:
    def test_should_list_add_numbers_tool(self, base_url: str):
        result = call(base_url, "tools/list")
        names = [tool["name"] for tool in result["tools"]]
        assert names == ["add_numbers"]

    def test_should_add_two_numbers(self, base_url: str):
        result = call(base_url, "tools/call", {
            "name": "add_numbers",
            "arguments": {"a": 1, "b": 2}
        })
        assert not result.get("isError"), result
        assert result["content"] == [
            {"type": "text", "text": "3"}
        ]
