import json
from collections.abc import Iterator

from fastapi.testclient import TestClient
import pytest

from ..server import app


HEADERS = {"Accept": "application/json, text/event-stream"}


@pytest.fixture(name="client", scope="module")
def _client() -> Iterator[TestClient]:
    """
    Shared because entering the app's lifespan starts the MCP
    session manager, which may only be started once.
    """
    with TestClient(app) as client:
        yield client


def call(client: TestClient, method: str, params=None) -> dict:
    body = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        body["params"] = params
    response = client.post(
        "/gradio_api/mcp/", json=body, headers=HEADERS
    )
    response.raise_for_status()
    for line in response.text.splitlines():
        if line.startswith("data:"):
            return json.loads(line[5:])["result"]
    raise AssertionError(f"no data in: {response.text!r}")


class TestMcpEndpoint:
    def test_should_list_add_numbers_tool(self, client: TestClient):
        result = call(client, "tools/list")
        names = [tool["name"] for tool in result["tools"]]
        assert names == ["add_numbers"]

    def test_should_add_two_numbers(self, client: TestClient):
        """
        The tool has to run without the Gradio app being served,
        which is what `queue=False` in the server makes possible.
        """
        result = call(client, "tools/call", {
            "name": "add_numbers",
            "arguments": {"a": 1, "b": 2}
        })
        assert not result.get("isError"), result
        assert result["content"] == [{"type": "text", "text": "3"}]
