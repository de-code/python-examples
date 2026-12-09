from gradio.mcp import GradioMCPServer

from ..server import demo


class TestToolNaming:
    def test_should_name_tool_after_function_not_api_name(self):
        """
        This pins gradio's behaviour rather than ours. If it
        changes, this test should flip to expecting
        `add_numbers`, and the README and any write-up
        repeating the current behaviour need updating.

        See github.com/gradio-app/gradio/issues/13989
        """
        mcp_server = GradioMCPServer(demo)
        assert mcp_server.tool_to_endpoint == {
            "add_numbers_fn": "/add_numbers"
        }
