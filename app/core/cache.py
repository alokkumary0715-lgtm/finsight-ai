from threading import RLock

from cachetools import TTLCache


# Stock price cache - 5 minutes
stock_price_cache = TTLCache(
    maxsize=500,
    ttl=300
)


# Financial statements cache - 24 hours
financial_statement_cache = TTLCache(
    maxsize=500,
    ttl=86400
)


# Thread safety
cache_lock = RLock()
balance_sheet_cache = TTLCache(
    maxsize=500,
    ttl=86400
)