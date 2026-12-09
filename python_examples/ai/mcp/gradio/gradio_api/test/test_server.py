from gradio.mcp import GradioMCPServer

from ..server import demo


class TestInputSchema:
    def test_should_take_the_schema_from_type_hints(self):
        """
        `gr.api` takes no input components, so the schema
        comes from the function signature alone.
        """
        mcp_server = GradioMCPServer(demo)
        schema, _ = mcp_server.get_input_schema("add_numbers")
        assert schema == {
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"}
            },
            "required": ["a", "b"]
        }
