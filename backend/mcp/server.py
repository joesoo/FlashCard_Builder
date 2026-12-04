from flaskmcp import tool


@tool(name="ping", description="Health check tool")
def ping() -> str:
    return "pong"
