from gradio.mcp import GradioMCPServer

from ..server import demo


class TestInputSchema:
    def test_should_use_the_patched_api_info(self):
        """
        The component is a `Textbox`, but the patched
        `api_info` is what reaches the tool schema.
        """
        mcp_server = GradioMCPServer(demo)
        schema, _ = mcp_server.get_input_schema("dummy_fn")
        assert schema == {
            "type": "object",
            "properties": {
                "a": {
                    "type": "string",
                    "minLength": 2,
                    "maxLength": 10
                }
            },
            "required": ["a"]
        }
