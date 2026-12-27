import sys
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check_mcp_tools():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "app.mcp_server.financial_server"
        ]
    )

    async with stdio_client(server_params) as (
        read,
        write
    ):

        async with ClientSession(
            read,
            write
        ) as session:

            # Initialize connection

            await session.initialize()

            print("MCP Connected Successfully")

            # Discover tools

            response = await session.list_tools()

            print("\nAVAILABLE MCP TOOLS")
            print("-" * 50)

            for index, tool in enumerate(
                response.tools,
                start=1
            ):

                print(f"{index}. {tool.name}")

            print(
                "\nTotal Tools:",
                len(response.tools)
            )

            # Verify registered tools

            expected_tools = {
                "fetch_stock_price",
                "fetch_financial_statements",
                "fetch_balance_sheet",
                "calculate_revenue_growth",
                "calculate_profit_margin",
                "calculate_debt_to_equity"
            }

            actual_tools = {
                tool.name for tool in response.tools
            }

            assert expected_tools == actual_tools

            # Execute calculation tool

            result = await session.call_tool(
                "calculate_revenue_growth",
                arguments={
                    "previous_revenue": 1000,
                    "current_revenue": 1500
                }
            )

            assert not result.isError

            print("\nREVENUE GROWTH RESULT")

            for content in result.content:

                if content.type == "text":
                    print(content.text)


def test_mcp_connection():

    asyncio.run(check_mcp_tools())


if __name__ == "__main__":

    asyncio.run(check_mcp_tools())