import yfinance as yf


def main():

    # Create ticker object
    stock = yf.Ticker("TCS.NS")

    # Fetch historical stock prices
    history = stock.history(period="5d")

    print("\nSTOCK PRICE HISTORY")
    print("-" * 50)
    print(history)

    # Income statement
    print("\nINCOME STATEMENT")
    print("-" * 50)
    print(stock.financials)

    # Balance sheet
    print("\nBALANCE SHEET")
    print("-" * 50)
    print(stock.balance_sheet)

    # Cash flow statement
    print("\nCASH FLOW STATEMENT")
    print("-" * 50)
    print(stock.cashflow)


if __name__ == "__main__":
    main()