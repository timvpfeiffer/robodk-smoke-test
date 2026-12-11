"""Smoke test for mcp_server.py: starts it over stdio like an MCP host would,
lists the tools and calls a few of them. RoboDK must be open with the drawing station.

Usage: python test_mcp_server.py            # read-only + one refusal
       python test_mcp_server.py --move     # also moves the top box off the tower and back
"""
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = os.path.dirname(os.path.abspath(__file__))


def text(result):
    return "\n".join(c.text for c in result.content if hasattr(c, "text"))


async def main(move: bool):
    params = StdioServerParameters(command=sys.executable, args=[os.path.join(HERE, "mcp_server.py")])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("TOOLS:", ", ".join(t.name for t in tools.tools))

            print("\n> list_station()")
            print(text(await session.call_tool("list_station", {})))

            print("\n> pick_place(box='Box 99', x=500, y=500)   # expect a refusal")
            print(text(await session.call_tool("pick_place", {"box": "Box 99", "x": 500, "y": 500})))

            print("\n> set_speed(factor=50)   # expect a refusal")
            print(text(await session.call_tool("set_speed", {"factor": 50})))

            if move:
                print("\n> pick_place(box='Box 10', x=300, y=300)")
                print(text(await session.call_tool("pick_place", {"box": "Box 10", "x": 300, "y": 300})))
                print("\n> stack(base='Box 9', boxes=['Box 10'])   # put it back on the tower")
                print(text(await session.call_tool("stack", {"base": "Box 9", "boxes": ["Box 10"]})))


if __name__ == "__main__":
    asyncio.run(main("--move" in sys.argv))
