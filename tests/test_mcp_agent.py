
import asyncio

from app.agents.mcp_financial_agent import (
    run_mcp_financial_agent
)


async def main():

    query = """
    Perform a financial analysis of TCS.

    Calculate:
    1. Latest available stock price
    2. Annual revenue growth
    3. Net profit margin
    4. Debt-to-equity ratio

    Use the available tools.
    Mention financial reporting dates
    and data sources.
    """

    result = await run_mcp_financial_agent(
        user_query=query
    )

    print("\nFINAL MCP AGENT RESPONSE")
    print("-" * 60)
    print(result)


if __name__ == "__main__":

    asyncio.run(main())