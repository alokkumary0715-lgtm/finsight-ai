from mcp.server.fastmcp import FastMCP

from app.services.market_data_service import (
    get_stock_price,
    get_financial_statements,
    get_balance_sheet
)

from app.tools.financial_tools import (
    calculate_revenue_growth as revenue_growth_tool,
    calculate_profit_margin as profit_margin_tool,
    calculate_debt_to_equity as debt_equity_tool
)


# Initialize MCP Server

mcp = FastMCP("FinSight Financial Server")


# Tool 1: Stock Price

@mcp.tool()
def fetch_stock_price(ticker: str) -> dict:
    """
    Fetch latest available daily stock price,
    open, high, low, close and volume.

    Examples: TCS.NS, INFY.NS, AAPL, MSFT.
    """

    return get_stock_price(ticker)


# Tool 2: Financial Statements

@mcp.tool()
def fetch_financial_statements(ticker: str) -> dict:
    """
    Fetch annual revenue, previous revenue,
    net profit and financial reporting periods.

    Use before calculating company-specific
    revenue growth and profit margins.
    """

    return get_financial_statements(ticker)


# Tool 3: Balance Sheet

@mcp.tool()
def fetch_balance_sheet(ticker: str) -> dict:
    """
    Fetch total debt and shareholders' equity
    from the latest annual balance sheet.

    Use before calculating debt-to-equity ratio.
    """

    return get_balance_sheet(ticker)


# Tool 4: Revenue Growth

@mcp.tool()
def calculate_revenue_growth(
    previous_revenue: float,
    current_revenue: float
) -> float:
    """
    Calculate revenue growth percentage
    between two comparable financial periods.
    """

    return revenue_growth_tool.invoke({
        "previous_revenue": previous_revenue,
        "current_revenue": current_revenue
    })


# Tool 5: Profit Margin

@mcp.tool()
def calculate_profit_margin(
    net_profit: float,
    revenue: float
) -> float:
    """
    Calculate net profit margin percentage
    using net profit and total revenue.
    """

    return profit_margin_tool.invoke({
        "net_profit": net_profit,
        "revenue": revenue
    })


# Tool 6: Debt-to-Equity

@mcp.tool()
def calculate_debt_to_equity(
    total_debt: float,
    shareholder_equity: float
) -> float:
    """
    Calculate debt-to-equity ratio using
    total debt and shareholders' equity.
    """

    return debt_equity_tool.invoke({
        "total_debt": total_debt,
        "shareholder_equity": shareholder_equity
    })


if __name__ == "__main__":

    mcp.run(transport="stdio")