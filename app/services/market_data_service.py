import yfinance as yf
import pandas as pd

from cachetools import cached
from cachetools.keys import hashkey

from app.core.cache import (
    stock_price_cache,
    financial_statement_cache,
    cache_lock,
    balance_sheet_cache
)

from app.core.retry import market_retry
from app.core.logger import get_logger


logger = get_logger(__name__)


# Stock Price Service

@cached(
    cache=stock_price_cache,
    key=lambda ticker: hashkey(ticker.strip().upper()),
    lock=cache_lock,
    info=True
)
@market_retry
def get_stock_price(ticker: str) -> dict:

    ticker = ticker.strip().upper()

    if not ticker:
        raise ValueError("Ticker cannot be empty.")

    logger.info(
        "Fetching stock price for %s",
        ticker
    )

    stock = yf.Ticker(ticker)

    history = stock.history(
        period="5d",
        auto_adjust=False,
        timeout=10,
        raise_errors=True
    )

    if history.empty:
        raise ValueError(
            f"No market data found for {ticker}"
        )

    latest = history.iloc[-1]

    required_fields = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    if latest[required_fields].isna().any():
        raise ValueError("Incomplete market data.")

    return {
        "ticker": ticker,
        "date": latest.name.strftime("%Y-%m-%d"),
        "currency": stock.history_metadata.get("currency"),
        "open": round(float(latest["Open"]), 2),
        "high": round(float(latest["High"]), 2),
        "low": round(float(latest["Low"]), 2),
        "close": round(float(latest["Close"]), 2),
        "volume": int(latest["Volume"]),
        "source": "Yahoo Finance"
    }


# Financial Statement Service

@cached(
    cache=financial_statement_cache,
    key=lambda ticker: hashkey(ticker.strip().upper()),
    lock=cache_lock,
    info=True
)
@market_retry
def get_financial_statements(ticker: str) -> dict:

    ticker = ticker.strip().upper()

    if not ticker:
        raise ValueError("Ticker cannot be empty.")

    logger.info(
        "Fetching financial statements for %s",
        ticker
    )

    stock = yf.Ticker(ticker)

    financials = stock.income_stmt

    if financials.empty:
        raise ValueError(
            f"No financial statements found for {ticker}"
        )

    financials = financials.sort_index(
        axis=1,
        ascending=False
    )

    required_metrics = [
        "Total Revenue",
        "Net Income"
    ]

    for metric in required_metrics:

        if metric not in financials.index:
            raise ValueError(
                f"Missing financial metric: {metric}"
            )

    if len(financials.columns) < 2:
        raise ValueError(
            "At least two financial periods are required."
        )

    current_year = financials.columns[0]
    previous_year = financials.columns[1]

    current_revenue = financials.loc[
        "Total Revenue", current_year
    ]

    previous_revenue = financials.loc[
        "Total Revenue", previous_year
    ]

    net_profit = financials.loc[
        "Net Income", current_year
    ]

    values = [
        current_revenue,
        previous_revenue,
        net_profit
    ]

    if any(pd.isna(value) for value in values):
        raise ValueError(
            "Incomplete financial statement data."
        )

    return {
        "ticker": ticker,
        "current_period": current_year.strftime("%Y-%m-%d"),
        "previous_period": previous_year.strftime("%Y-%m-%d"),
        "current_revenue": float(current_revenue),
        "previous_revenue": float(previous_revenue),
        "net_profit": float(net_profit),
        "currency": stock.info.get("financialCurrency"),
        "unit": "Base currency units",
        "source": "Yahoo Finance"
    }
@cached(
    cache=balance_sheet_cache,
    key=lambda ticker: hashkey(ticker.strip().upper()),
    lock=cache_lock,
    info=True
)
@market_retry
def get_balance_sheet(ticker: str) -> dict:

    ticker = ticker.strip().upper()

    if not ticker:
        raise ValueError("Ticker cannot be empty.")

    logger.info(
        "Fetching balance sheet for %s",
        ticker
    )

    stock = yf.Ticker(ticker)

    balance_sheet = stock.balance_sheet

    if balance_sheet.empty:
        raise ValueError(
            f"No balance sheet found for {ticker}"
        )

    # Sort latest financial periods first

    balance_sheet = balance_sheet.sort_index(
        axis=1,
        ascending=False
    )

    required_metrics = [
        "Total Debt",
        "Stockholders Equity"
    ]

    # Validate required financial metrics

    for metric in required_metrics:

        if metric not in balance_sheet.index:
            raise ValueError(
                f"Missing balance sheet metric: {metric}"
            )

    latest_period = balance_sheet.columns[0]

    # Extract financial data

    total_debt = balance_sheet.loc[
        "Total Debt",
        latest_period
    ]

    equity = balance_sheet.loc[
        "Stockholders Equity",
        latest_period
    ]

    # Validate missing values

    if pd.isna(total_debt) or pd.isna(equity):
        raise ValueError(
            "Incomplete balance sheet data."
        )

    if total_debt < 0:
        raise ValueError(
            "Invalid negative total debt."
        )

    return {
        "ticker": ticker,
        "reporting_period": latest_period.strftime(
            "%Y-%m-%d"
        ),
        "total_debt": float(total_debt),
        "shareholder_equity": float(equity),
        "currency": stock.info.get("financialCurrency"),
        "unit": "Base currency units",
        "source": "Yahoo Finance"
    }