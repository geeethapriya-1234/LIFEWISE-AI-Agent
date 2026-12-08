from app.tool_registry import get_tool


def execute_tool(tool_name, a, b):

    tool = get_tool(tool_name)

    if tool is None:
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' not found."
        }

    try:
        a = float(a)
        b = float(b)

        result = tool(a, b)

        return {
            "tool_used": tool_name,
            "result": result,
            "status": "success"
        }

    except (ValueError, TypeError) as error:
        return {
            "status": "error",
            "message": str(error)
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }


if __name__ == "__main__":

    test_cases = [
        ("add", 10, 5),
        ("subtract", 10, 5),
        ("multiply", 10, 5),
        ("divide", 10, 5),
    ]

    for tool_name, a, b in test_cases:
        print(f"\nTesting {tool_name}:")
        print(execute_tool(tool_name, a, b))