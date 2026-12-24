from langchain_core.tools import tool


@tool
def calculate_revenue_growth(
    previous_revenue: float,
    current_revenue: float
) -> float:
    """
    Calculate revenue growth percentage between two periods.
    Both revenues must use the same currency and unit.
    """

    if previous_revenue <= 0:
        raise ValueError("Previous revenue must be positive.")

    growth = (
        (current_revenue - previous_revenue)
        / previous_revenue
    ) * 100

    return round(growth, 2)


@tool
def calculate_profit_margin(
    net_profit: float,
    revenue: float
) -> float:
    """
    Calculate net profit margin percentage
    using net profit and total revenue.
    """

    if revenue <= 0:
        raise ValueError("Revenue must be positive.")

    margin = (net_profit / revenue) * 100

    return round(margin, 2)


@tool
def calculate_debt_to_equity(
    total_debt: float,
    shareholder_equity: float
) -> float:
    """
    Calculate debt-to-equity ratio using total debt
    and positive shareholder equity.
    """

    if shareholder_equity <= 0:
        raise ValueError("Equity must be positive.")

    ratio = total_debt / shareholder_equity

    return round(ratio, 2)