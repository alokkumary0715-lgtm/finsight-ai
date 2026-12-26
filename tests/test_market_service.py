import pytest
import pandas as pd

from unittest.mock import patch, MagicMock

from app.services.market_data_service import (
    get_stock_price,
    get_financial_statements,
    get_balance_sheet
)


# Clear cache before and after every test

@pytest.fixture(autouse=True)
def clear_cache():

    get_stock_price.cache_clear()
    get_financial_statements.cache_clear()
    get_balance_sheet.cache_clear()

    yield

    get_stock_price.cache_clear()
    get_financial_statements.cache_clear()
    get_balance_sheet.cache_clear()


# Test 1: Stock price retrieval

@patch("app.services.market_data_service.yf.Ticker")
def test_get_stock_price(mock_ticker):

    mock_stock = MagicMock()

    mock_stock.history.return_value = pd.DataFrame(
        {
            "Open": [2450],
            "High": [2550],
            "Low": [2400],
            "Close": [2500],
            "Volume": [100000]
        },
        index=pd.to_datetime(["2026-03-31"])
    )

    mock_stock.history_metadata = {
        "currency": "INR"
    }

    mock_ticker.return_value = mock_stock

    result = get_stock_price("TCS.NS")

    assert result["ticker"] == "TCS.NS"
    assert result["close"] == 2500
    assert result["currency"] == "INR"
    assert result["volume"] == 100000
    assert result["date"] == "2026-03-31"

    mock_ticker.assert_called_once_with("TCS.NS")


# Test 2: Empty market data

@patch("app.services.market_data_service.yf.Ticker")
def test_empty_stock_data(mock_ticker):

    mock_stock = MagicMock()

    mock_stock.history.return_value = pd.DataFrame()

    mock_ticker.return_value = mock_stock

    with pytest.raises(ValueError):

        get_stock_price("INVALID")


# Test 3: Financial statement extraction

@patch("app.services.market_data_service.yf.Ticker")
def test_financial_statements(mock_ticker):

    mock_stock = MagicMock()

    mock_stock.income_stmt = pd.DataFrame(
        {
            pd.Timestamp("2026-03-31"): [
                1500, 300
            ],
            pd.Timestamp("2025-03-31"): [
                1000, 200
            ]
        },
        index=[
            "Total Revenue",
            "Net Income"
        ]
    )

    mock_stock.info = {
        "financialCurrency": "INR"
    }

    mock_ticker.return_value = mock_stock

    result = get_financial_statements("TCS.NS")

    assert result["current_revenue"] == 1500
    assert result["previous_revenue"] == 1000
    assert result["net_profit"] == 300
    assert result["currency"] == "INR"


# Test 4: Balance sheet extraction

@patch("app.services.market_data_service.yf.Ticker")
def test_balance_sheet(mock_ticker):

    mock_stock = MagicMock()

    mock_stock.balance_sheet = pd.DataFrame(
        {
            pd.Timestamp("2026-03-31"): [
                500, 1000
            ]
        },
        index=[
            "Total Debt",
            "Stockholders Equity"
        ]
    )

    mock_stock.info = {
        "financialCurrency": "INR"
    }

    mock_ticker.return_value = mock_stock

    result = get_balance_sheet("TCS.NS")

    assert result["total_debt"] == 500
    assert result["shareholder_equity"] == 1000


# Test 5: Cache verification

@patch("app.services.market_data_service.yf.Ticker")
def test_stock_price_cache(mock_ticker):

    mock_stock = MagicMock()

    mock_stock.history.return_value = pd.DataFrame(
        {
            "Open": [100],
            "High": [120],
            "Low": [90],
            "Close": [110],
            "Volume": [5000]
        },
        index=pd.to_datetime(["2026-03-31"])
    )

    mock_stock.history_metadata = {
        "currency": "INR"
    }

    mock_ticker.return_value = mock_stock

    first_result = get_stock_price("TCS.NS")
    second_result = get_stock_price("tcs.ns")

    assert first_result == second_result

    assert get_stock_price.cache_info().hits == 1
    assert get_stock_price.cache_info().misses == 1

    mock_ticker.assert_called_once()


# Test 6: Invalid input

@patch("app.services.market_data_service.yf.Ticker")
def test_empty_ticker(mock_ticker):

    with pytest.raises(ValueError):

        get_stock_price("")

    mock_ticker.assert_not_called()