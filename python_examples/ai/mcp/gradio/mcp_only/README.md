# MCP Server Only Example

This example serves the MCP server on its own, without the Gradio UI, by
mounting `GradioMCPServer` into a FastAPI app.

If you want the UI as well, there is no need for any of this. Pass
`mcp_server=True` to `gr.mount_gradio_app` instead:

```python
app = gr.mount_gradio_app(app, demo, path="/", mcp_server=True)
```

## Run

```console
$ uv run fastapi dev python_examples/ai/mcp/gradio/mcp_only/server.py
      INFO   Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
      ...
      INFO   Application startup complete.
```

The MCP server will be available in the `Streamable HTTP` transport mode:
`http://127.0.0.1:8000/gradio_api/mcp/`

Two things make this work:

- `handle_streamable_http` only answers paths ending in `/gradio_api/mcp`,
  so it has to be mounted there rather than on a path of your choosing.
- `queue=False` lets Gradio run the tool in-process. A queued tool is called
  back over HTTP against the Gradio app, which is not being served here, so
  the call fails while listing tools still works.
