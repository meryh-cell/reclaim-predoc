
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["src/mcp_server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("Available MCP tools:")
            for tool in tools.tools:
                print("-", tool.name)

            result = await session.call_tool(
    "recommend_route",
    {
        "journey_id": "J99",
        "preference": "balanced"
    }
)

            print("\nInvalid journey test:")
            print("Is error:", result.isError)
            print("Result:", result.content)

            result = await session.call_tool(
                "save_preference",
                {
                    "journey_id": "J02",
                    "preference": "lowest_pm25_within_time_budget",
                    "max_extra_minutes": 5
                }
            )

            print("\nSave preference result:")
            print("Is error:", result.isError)
            print("Result:", result.content)
            result = await session.call_tool(
                "revoke_preference",
                {"journey_id": "J02"}
            )

            print("\nRevoke preference result:")
            print("Is error:", result.isError)
            print("Result:", result.content)


if __name__ == "__main__":
    asyncio.run(main())
