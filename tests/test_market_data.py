import json

from app.services.market_data_service import (
    get_stock_price
)


def main():

    tickers = [
        "TCS.NS",
        "INFY.NS",
        "RELIANCE.NS",
        "AAPL"
    ]

    for ticker in tickers:

        try:

            result = get_stock_price(ticker)

            print(json.dumps(result, indent=4))

        except ValueError as error:

            print(f"Error: {error}")


if __name__ == "__main__":
    main()