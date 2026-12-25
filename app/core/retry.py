import logging

from tenacity import (
    retry,
    stop_after_attempt,
    wait_random_exponential,
    retry_if_exception_type,
    before_sleep_log
)

from curl_cffi.requests.exceptions import (
    Timeout,
    ConnectionError as CurlConnectionError
)

from yfinance.exceptions import YFRateLimitError

from app.core.logger import get_logger


logger = get_logger(__name__)


market_retry = retry(

    stop=stop_after_attempt(3),

    wait=wait_random_exponential(
        multiplier=1,
        max=10
    ),

    retry=retry_if_exception_type((
        TimeoutError,
        ConnectionError,
        Timeout,
        CurlConnectionError,
        YFRateLimitError
    )),

    before_sleep=before_sleep_log(
        logger,
        logging.WARNING
    ),

    reraise=True
)