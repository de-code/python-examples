from fastapi.testclient import TestClient

from ..server import app


HEADERS = {
    "Accept": "application/json, text/event-stream",
    "Content-Type": "application/json"
}


def initialise_session(client: TestClient) -> str:
    """
    `mount_http()` serves a stateful Streamable HTTP server, so
    every call after the handshake carries the session id.
    """
    response = client.post(
        "/mcp",
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "test", "version": "1"}
            }
        },
        headers=HEADERS
    )
    response.raise_for_status()
    session_id = response.headers["mcp-session-id"]
    client.post(
        "/mcp",
        json={
            "jsonrpc": "2.0",
            "method": "notifications/initialized"
        },
        headers={**HEADERS, "mcp-session-id": session_id}
    )
    return session_id


class TestMcpEndpoint:
    def test_should_list_add_numbers_tool(self):
        with TestClient(app) as client:
            session_id = initialise_session(client)
            response = client.post(
                "/mcp",
                json={
                    "jsonrpc": "2.0",
                    "id": 2,
                    "method": "tools/list"
                },
                headers={
                    **HEADERS, "mcp-session-id": session_id
                }
            )
            response.raise_for_status()
            tools = response.json()["result"]["tools"]
            names = [tool["name"] for tool in tools]
            assert names == ["add_numbers"]


class TestRestEndpoint:
    def test_should_not_serve_the_rest_route(self):
        """
        The REST app is only handed to `FastApiMCP`, so the
        served app exposes the tool without the route it was
        generated from.
        """
        with TestClient(app) as client:
            response = client.get(
                "/add_numbers", params={"a": 1, "b": 2}
            )
            assert response.status_code == 404
