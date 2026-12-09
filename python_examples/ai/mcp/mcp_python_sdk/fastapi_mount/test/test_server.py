from fastapi.testclient import TestClient

from ..server import app


class TestMcpEndpoint:
    def test_should_add_two_numbers(self):
        """
        The server sets `stateless_http`, so the call needs
        no `initialize` handshake.

        `base_url` sets the `Host` header, which the SDK's
        DNS rebinding protection checks against
        `127.0.0.1:*`, `localhost:*` and `[::1]:*`. The port
        has to be there for the pattern to match, but its
        value does not matter.
        """
        with TestClient(
            app, base_url="http://127.0.0.1:8000"
        ) as client:
            response = client.post(
                "/example/mcp",
                json={
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "tools/call",
                    "params": {
                        "name": "add_numbers",
                        "arguments": {"a": 1, "b": 2}
                    }
                },
                headers={
                    "Accept": (
                        "application/json, text/event-stream"
                    )
                }
            )
            response.raise_for_status()
            result = response.json()["result"]
            assert not result.get("isError"), result
            assert result["content"] == [
                {"type": "text", "text": "3"}
            ]
