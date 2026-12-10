from mcp.server.fastmcp import FastMCP

mcp = FastMCP("oasis")


@mcp.tool(name="get_weather", description="获取天气")
def get_weather() -> str:
    return "天气晴朗"


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
