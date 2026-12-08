
from tools.math_tool import TOOLS

TOOL_DESCRIPTIONS = {
    "add": "Adds two numbers.",
    "subtract": "Subtracts the second number from the first.",
    "multiply": "Multiplies two numbers.",
    "divide": "Divides the first number by the second."
}


def get_tool(tool_name):
    return TOOLS.get(tool_name)


def list_tools():
    return list(TOOLS.keys())


def get_tool_descriptions():
    return TOOL_DESCRIPTIONS


if __name__ == "__main__":
    print("ORCHESTRATE AGENT - TOOL KNOWLEDGE")

    for name, description in get_tool_descriptions().items():
        print(f"{name}: {description}")
