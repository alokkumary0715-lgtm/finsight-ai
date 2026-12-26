import json

from app.services.market_data_service import (
    get_balance_sheet
)


def main():

    tickers = [
        "TCS.NS",
        "INFY.NS",
        "RELIANCE.NS",
        "MSFT"
    ]

    for ticker in tickers:

        try:

            result = get_balance_sheet(ticker)

            print("\n" + "-" * 50)

            print(
                json.dumps(
                    result,
                    indent=4
                )
            )

        except Exception as error:

            print(
                f"Failed for {ticker}: {error}"
            )


if __name__ == "__main__":
    main()