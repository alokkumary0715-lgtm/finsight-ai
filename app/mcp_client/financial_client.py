import sys
import asyncio

from mcp import ClientSession
from mcp import StdioServerParameters

from mcp.client.stdio import stdio_client


async def run_mcp_client():

    # Step 1: Configure MCP Server

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "app.mcp_server.financial_server"
        ]
    )

    # Step 2: Start server and establish connection

    async with stdio_client(server_params) as (
        read,
        write
    ):

        # Step 3: Create MCP session

        async with ClientSession(
            read,
            write
        ) as session:

            # Step 4: Initialize connection

            await session.initialize()

            print("MCP Server connected successfully!")

            # Step 5: Discover available tools

            response = await session.list_tools()

            print("\nAVAILABLE TOOLS")
            print("-" * 50)

            for tool in response.tools:

                print("Tool Name:", tool.name)
                print("Description:", tool.description)
                print("Input Schema:", tool.inputSchema)

            # Step 6: Execute financial tool

            print("\nEXECUTING TOOL")
            print("-" * 50)

            result = await session.call_tool(
                "fetch_stock_price",
                arguments={
                    "ticker": "TCS.NS"
                }
            )

            # Step 7: Display result

            if result.isError:
                print("Tool execution failed")
            else:
                print("Tool execution successful")

            for content in result.content:

                if content.type == "text":
                    print(content.text)


if __name__ == "__main__":

    asyncio.run(run_mcp_client())