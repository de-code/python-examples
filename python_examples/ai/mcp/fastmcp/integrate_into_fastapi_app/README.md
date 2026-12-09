# Integrate FastMCP into FastAPI App

Simple [FastMCP server integrated into FastAPI App](https://gofastmcp.com/deployment/asgi) example.

## Run

```bash
uv run uvicorn python_examples.ai.mcp.fastmcp.integrate_into_fastapi_app.server:app
```

Streamable MCP Server available under: `http://127.0.0.1:8000/example/mcp`

## Unit Tests

```bash
uv run pytest python_examples/ai/mcp/fastmcp/integrate_into_fastapi_app/test
```
