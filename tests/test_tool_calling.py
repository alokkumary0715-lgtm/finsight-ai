from langchain_core.messages import HumanMessage

from app.core.llm import get_llm

from app.tools.financial_tools import (
    calculate_revenue_growth,
    calculate_profit_margin,
    calculate_debt_to_equity
)


def main():

    llm = get_llm()

    tools = [
        calculate_revenue_growth,
        calculate_profit_margin,
        calculate_debt_to_equity
    ]

    llm_with_tools = llm.bind_tools(tools)

    messages = [
        HumanMessage(
            content=(
                "My previous year revenue was 1000 crore "
                "and current year revenue is 1500 crore. "
                "Use the appropriate tool to calculate "
                "revenue growth."
            )
        )
    ]

    response = llm_with_tools.invoke(messages)

    print("Tool Calls:")
    print(response.tool_calls)


if __name__ == "__main__":
    main()