import asyncio

from mcp import ClientSession

from mcp.client.streamable_http import (
    streamablehttp_client
)


MCP_URL = "http://127.0.0.1:8001/mcp"


async def check_http_server():

    async with streamablehttp_client(
        MCP_URL
    ) as (read, write, _):

        async with ClientSession(
            read,
            write
        ) as session:

            # Initialize connection

            await session.initialize()

            print("HTTP MCP Server Connected")

            # Discover tools

            tools = await session.list_tools()

            print("\nAVAILABLE TOOLS")

            for tool in tools.tools:
                print(tool.name)

            # Discover resources

            resources = await session.list_resources()

            print(
                "\nTotal Resources:",
                len(resources.resources)
            )

            # Discover prompts

            prompts = await session.list_prompts()

            print(
                "Total Prompts:",
                len(prompts.prompts)
            )

            # Execute calculation

            result = await session.call_tool(
                "calculate_profit_margin",
                arguments={
                    "net_profit": 300,
                    "revenue": 1500
                }
            )

            assert not result.isError

            print("\nProfit Margin Result:")

            for content in result.content:

                if content.type == "text":
                    print(content.text)

            # Verify capabilities

            assert len(tools.tools) == 6
            assert len(resources.resources) == 2
            assert len(prompts.prompts) == 2


def test_http_server():

    asyncio.run(check_http_server())


if __name__ == "__main__":

    asyncio.run(check_http_server())