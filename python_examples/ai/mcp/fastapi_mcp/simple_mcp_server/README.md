# Simple MCP Server

## Run

```bash
uv run uvicorn python_examples.ai.mcp.fastapi_mcp.simple_mcp_server.server:app
```

The regular FastAPI server will be available on port `8000` with the MCP server mounted in `Streamable HTTP` mode on `/mcp`.

That means you can interact with the tool directly via the REST API on `/add_numbers` (or use `/docs`).
