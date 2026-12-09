# FastAPI Mount

This example mounts the Gradio app and its MCP server into an existing
FastAPI app, by passing `mcp_server=True` to `gr.mount_gradio_app`.

## Run

```bash
uv run uvicorn python_examples.ai.mcp.gradio.fastapi_mount.server:app
```

The Gradio App will be available under: `http://127.0.0.1:8000`

The MCP server will be available in the `Streamable HTTP` transport mode under: `http://127.0.0.1:8000/gradio_api/mcp/`

To serve the MCP server without the Gradio UI, see [mcp_only](../mcp_only).
