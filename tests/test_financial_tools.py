import pytest

from app.tools.financial_tools import (
    calculate_revenue_growth,
    calculate_profit_margin,
    calculate_debt_to_equity
)


def test_revenue_growth():

    result = calculate_revenue_growth.invoke({
        "previous_revenue": 1000,
        "current_revenue": 1200
    })

    assert result == 20.0


def test_profit_margin():

    result = calculate_profit_margin.invoke({
        "net_profit": 200,
        "revenue": 1000
    })

    assert result == 20.0


def test_debt_to_equity():

    result = calculate_debt_to_equity.invoke({
        "total_debt": 500,
        "shareholder_equity": 1000
    })

    assert result == 0.5


def test_zero_revenue():

    with pytest.raises(ValueError):

        calculate_revenue_growth.invoke({
            "previous_revenue": 0,
            "current_revenue": 1200
        })