import pytest
import pandas as pd

from unittest.mock import patch, MagicMock
from tenacity import wait_none

from app.services.market_data_service import (
    get_stock_price
)


@pytest.fixture(autouse=True)
def setup_retry_test(monkeypatch):

    get_stock_price.cache_clear()

    # Disable waiting during tests
    monkeypatch.setattr(
        get_stock_price.__wrapped__.retry,
        "wait",
        wait_none()
    )

    yield

    get_stock_price.cache_clear()


@pytest.fixture
def stock_data():

    return pd.DataFrame(
        {
            "Open": [100],
            "High": [120],
            "Low": [90],
            "Close": [110],
            "Volume": [5000]
        },
        index=pd.to_datetime(["2026-03-31"])
    )


# Test 1: Success without retry

@patch("app.services.market_data_service.yf.Ticker")
def test_success_without_retry(mock_ticker, stock_data):

    stock = MagicMock()

    stock.history.return_value = stock_data

    stock.history_metadata = {"currency": "INR"}

    mock_ticker.return_value = stock

    result = get_stock_price("TCS.NS")

    assert result["close"] == 110
    assert stock.history.call_count == 1


# Test 2: First attempt fails

@patch("app.services.market_data_service.yf.Ticker")
def test_retry_once(mock_ticker, stock_data):

    stock = MagicMock()

    stock.history.side_effect = [
        TimeoutError("Network timeout"),
        stock_data
    ]

    stock.history_metadata = {"currency": "INR"}

    mock_ticker.return_value = stock

    result = get_stock_price("TCS.NS")

    assert result["close"] == 110
    assert stock.history.call_count == 2


# Test 3: First two attempts fail

@patch("app.services.market_data_service.yf.Ticker")
def test_retry_twice(mock_ticker, stock_data):

    stock = MagicMock()

    stock.history.side_effect = [
        TimeoutError("First timeout"),
        ConnectionError("Connection failed"),
        stock_data
    ]

    stock.history_metadata = {"currency": "INR"}

    mock_ticker.return_value = stock

    result = get_stock_price("TCS.NS")

    assert result["close"] == 110
    assert stock.history.call_count == 3


# Test 4: All attempts fail

@patch("app.services.market_data_service.yf.Ticker")
def test_retry_exhausted(mock_ticker):

    stock = MagicMock()

    stock.history.side_effect = TimeoutError(
        "Service unavailable"
    )

    mock_ticker.return_value = stock

    with pytest.raises(TimeoutError):

        get_stock_price("TCS.NS")

    assert stock.history.call_count == 3


# Test 5: Non-retryable error

@patch("app.services.market_data_service.yf.Ticker")
def test_no_retry_on_value_error(mock_ticker):

    stock = MagicMock()

    stock.history.side_effect = ValueError(
        "Invalid ticker"
    )

    mock_ticker.return_value = stock

    with pytest.raises(ValueError):

        get_stock_price("INVALID")

    assert stock.history.call_count == 1