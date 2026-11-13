# Tool Naming

In this example we are looking at where the MCP tool name comes from.

The function and the `api_name` are deliberately different, which the other
examples do not show because they use the same name for both.

## Run

```console
$ uv run -m python_examples.ai.mcp.gradio.tool_naming.server
* Running on local URL:  http://127.0.0.1:7860
* To create a public link, set `share=True` in `launch()`.

🔨 Launching MCP server:
* Streamable HTTP URL: http://127.0.0.1:7860/gradio_api/mcp/
```

The MCP tool is named `add_numbers_fn`, after the function, while the REST
endpoint is `/add_numbers`, after the `api_name`. So `api_name` does not
rename the tool.

That has been [reported as a gradio
issue](https://github.com/gradio-app/gradio/issues/13989).

To control the tool name, name the function what you want the tool to be
called.
