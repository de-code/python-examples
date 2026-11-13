from fastapi import FastAPI
import gradio as gr
from gradio.mcp import GradioMCPServer


def add_numbers(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# queue=False lets Gradio run the tool in-process.
# A queued tool is called back over HTTP, which needs the
# Gradio app itself to be served.
with gr.Blocks() as demo:
    gr.api(add_numbers, api_name="add_numbers", queue=False)


mcp_server = GradioMCPServer(demo)

app = FastAPI(lifespan=mcp_server.lifespan)
# handle_streamable_http only answers paths ending in
# /gradio_api/mcp, so it has to be mounted there.
app.mount("/gradio_api/mcp", app=mcp_server.handle_streamable_http)
