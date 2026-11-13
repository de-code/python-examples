# Gradio Input Types

In this example we looking into overriding the `api_info`, used to generated MCP tools schema.

## Run

```console
$ uv run -m python_examples.ai.mcp.gradio.custom_input_api_info.server
* Running on local URL:  http://127.0.0.1:7860
* To create a public link, set `share=True` in `launch()`.

🔨 Launching MCP server:
* Streamable HTTP URL: http://127.0.0.1:7860/gradio_api/mcp/
```

The Gradio App will be available under: `http://127.0.0.1:7860`

The MCP server will be available in the `Streamable HTTP` transport mode under: `http://127.0.0.1:7860/gradio_api/mcp/`
