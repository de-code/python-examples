from gradio.mcp import GradioMCPServer

from ..server import demo


class TestInputSchema:
    def test_should_map_each_component_to_json_schema(self):
        """
        Pins how gradio translates each input component.
        A change here means the input type write-up needs
        updating.
        """
        mcp_server = GradioMCPServer(demo)
        schema, _ = mcp_server.get_input_schema("dummy_fn")
        assert schema["properties"] == {
            "param_0": {"type": "integer"},
            "param_1": {"type": "number"},
            "param_2": {
                "type": "integer",
                "description": (
                    "numeric value between 0 and 10"
                ),
                "default": 5
            },
            "param_3": {"type": "string"},
            "param_4": {"type": "boolean", "default": True},
            "param_5": {
                "enum": ["one", "two", "three"],
                "title": "Radio",
                "type": "string"
            },
            "param_6": {
                "type": "string",
                "enum": ["one", "two", "three"],
                "default": "one"
            },
            "param_7": {
                "type": "string",
                "description": "Formatted as YYYY-MM-DD"
            },
            "param_8": {
                "type": "string",
                "description": (
                    "Formatted as YYYY-MM-DD HH:MM:SS"
                )
            }
        }
        assert schema["required"] == [
            "param_0",
            "param_1",
            "param_3",
            "param_5",
            "param_7",
            "param_8"
        ]
