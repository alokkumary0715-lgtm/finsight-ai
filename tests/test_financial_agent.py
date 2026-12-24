from app.agents.financial_agent import run_financial_agent


def main():

    query = """
    A company had revenue of 1000 crore last year
    and 1500 crore this year.

    Its current net profit is 300 crore.

    Calculate:
    1. Revenue growth
    2. Net profit margin

    Explain both results.
    """

    result = run_financial_agent(query)

    print("\nFINAL ANSWER")
    print("-" * 50)
    print(result)


if __name__ == "__main__":
    main()