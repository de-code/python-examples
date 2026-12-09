from gradio.mcp import GradioMCPServer

from ..server import demo


class TestToolNames:
    def test_should_expose_a_tool_per_interface(self):
        mcp_server = GradioMCPServer(demo)
        assert mcp_server.tool_to_endpoint == {
            "add_numbers": "/add_numbers",
            "multiply_numbers": "/multiply_numbers"
        }
