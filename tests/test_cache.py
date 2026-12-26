from time import perf_counter

from app.services.market_data_service import (
    get_stock_price
)


def main():

    ticker = "TCS.NS"

    get_stock_price.cache_clear()

    # First call
    start = perf_counter()

    first_result = get_stock_price(ticker)

    first_time = perf_counter() - start

    # Second call
    start = perf_counter()

    second_result = get_stock_price(ticker)

    second_time = perf_counter() - start

    print("\nCACHE PERFORMANCE")
    print("-" * 40)

    print(f"First call: {first_time:.6f} seconds")

    print(f"Second call: {second_time:.6f} seconds")

    print("Same result:", first_result == second_result)

    print("Cache stats:", get_stock_price.cache_info())

    assert first_result == second_result
    assert get_stock_price.cache_info().hits == 1
    assert get_stock_price.cache_info().misses == 1


if __name__ == "__main__":
    main()