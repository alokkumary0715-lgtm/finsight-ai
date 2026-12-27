from mcp.server.fastmcp import FastMCP
import argparse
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

mcp = FastMCP(
    name="FinSight Financial Server",
    host="127.0.0.1",
    port=8001,
    stateless_http=True,
    json_response=True
)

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
@mcp.resource("finance://glossary")
def financial_glossary() -> str:
    """Provide definitions of financial metrics."""

    return """
    Revenue Growth:
    Percentage change in revenue between
    two comparable financial periods.

    Net Profit Margin:
    Net profit divided by total revenue
    multiplied by 100.

    Debt-to-Equity Ratio:
    Total debt divided by shareholders' equity.

    Market Capitalization:
    Share price multiplied by total
    outstanding shares.

    EBITDA:
    Earnings before interest, taxes,
    depreciation and amortization.
    """
# Resource 2: Supported Companies

@mcp.resource("finance://supported-companies")
def supported_companies() -> str:
    """Provide company ticker information."""

    return """
    Indian Companies:
    TCS = TCS.NS
    Infosys = INFY.NS
    Reliance = RELIANCE.NS
    Wipro = WIPRO.NS
    HDFC Bank = HDFCBANK.NS

    US Companies:
    Apple = AAPL
    Microsoft = MSFT
    NVIDIA = NVDA
    Tesla = TSLA
    Amazon = AMZN
    """


# Prompt 1: Company Analysis

@mcp.prompt()
def company_analysis(company: str) -> str:
    """Generate a financial analysis prompt."""

    return f"""
    Perform a financial analysis of {company}.

    Include:
    1. Latest available stock price
    2. Annual revenue growth
    3. Net profit margin
    4. Debt-to-equity ratio
    5. Financial reporting periods
    6. Data sources
    7. Data limitations

    Use available financial tools.
    Never fabricate financial figures.
    """


# Prompt 2: Company Comparison

@mcp.prompt()
def compare_companies(
    company_1: str,
    company_2: str
) -> str:
    """Generate a company comparison prompt."""

    return f"""
    Compare the financial performance of
    {company_1} and {company_2}.

    Include:
    - Annual Revenue Growth
    - Net Profit Margin
    - Debt-to-Equity Ratio
    - Latest Available Stock Price
    - Reporting Currency
    - Reporting Periods

    Present results in a comparison table.
    Mention differences in reporting currencies.
    Avoid unsupported financial conclusions.
    Use verified tool results.
    """
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--transport",
        choices=["stdio", "streamable-http"],
        default="stdio"
    )

    args = parser.parse_args()

    mcp.run(transport=args.transport)

