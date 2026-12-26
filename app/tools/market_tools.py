from langchain_core.tools import tool

from app.services.market_data_service import (
    get_stock_price,
    get_financial_statements,
    get_balance_sheet
)
@tool
def fetch_financial_statements(ticker: str) -> dict:
    """
    Fetch annual financial statements for a listed company.

    Returns:
    - Current annual revenue
    - Previous annual revenue
    - Current net profit
    - Financial reporting periods
    - Financial currency

    Use this tool before calculating company
    revenue growth or net profit margin when
    the user has not provided financial numbers.

    Examples:
    TCS = TCS.NS
    Infosys = INFY.NS
    Microsoft = MSFT
    """

    return get_financial_statements(ticker)

@tool
def fetch_stock_price(ticker: str) -> dict:
    """
    Fetch the latest available daily stock market data
    for a publicly listed company.

    Use this tool when the user requests stock price,
    opening price, closing price, high, low or volume.

    Examples:
    TCS = TCS.NS
    Infosys = INFY.NS
    Reliance = RELIANCE.NS
    Apple = AAPL
    Microsoft = MSFT
    """

    return get_stock_price(ticker)
@tool
def fetch_balance_sheet(ticker: str) -> dict:
    """
    Fetch the latest annual balance sheet
    of a publicly listed company.

    Returns:
    - Total debt
    - Shareholders' equity
    - Reporting period
    - Financial currency

    Use this tool before calculating a company's
    debt-to-equity ratio when financial figures
    are not provided by the user.

    Examples:
    TCS = TCS.NS
    Infosys = INFY.NS
    Reliance = RELIANCE.NS
    Microsoft = MSFT
    """

    return get_balance_sheet(ticker)