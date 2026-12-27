import sys
import asyncio

from pydantic import AnyUrl

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check_mcp_capabilities():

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

            await session.initialize()

            print("MCP Connected Successfully")

            # Discover Tools

            tools = await session.list_tools()

            print("\nAVAILABLE TOOLS")

            for tool in tools.tools:
                print(tool.name)

            # Discover Resources

            resources = await session.list_resources()

            print("\nAVAILABLE RESOURCES")

            for resource in resources.resources:
                print(resource.uri)

            # Read Resource

            glossary = await session.read_resource(
                AnyUrl("finance://glossary")
            )

            print("\nFINANCIAL GLOSSARY")

            print(glossary.contents[0].text)

            # Discover Prompts

            prompts = await session.list_prompts()

            print("\nAVAILABLE PROMPTS")

            for prompt in prompts.prompts:
                print(prompt.name)

            # Retrieve Prompt

            response = await session.get_prompt(
                "compare_companies",
                arguments={
                    "company_1": "TCS",
                    "company_2": "Infosys"
                }
            )

            print("\nGENERATED PROMPT")

            print(response.messages[0].content.text)

            # Assertions

            assert len(tools.tools) == 6

            assert len(resources.resources) == 2

            assert len(prompts.prompts) == 2

            assert "Revenue Growth" in glossary.contents[0].text

            assert "TCS" in response.messages[0].content.text

            assert "Infosys" in response.messages[0].content.text


def test_mcp_capabilities():

    asyncio.run(check_mcp_capabilities())


if __name__ == "__main__":

    asyncio.run(check_mcp_capabilities())