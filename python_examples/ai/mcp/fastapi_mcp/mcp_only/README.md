# MCP Server Only Example

This example is similar to the simple MCP server. However in this example, we are only enabling the MCP server and not the REST endpoints.

## Run

```bash
uv run uvicorn python_examples.ai.mcp.fastapi_mcp.mcp_only.server:app
```

The MCP server in `Streamable HTTP` mode is available under: `http://127.0.0.1:8000/mcp`
