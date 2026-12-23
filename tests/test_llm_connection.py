from app.core.llm import get_llm


def main():

    llm = get_llm()

    response = llm.invoke(
        "What is revenue growth? Explain in two lines."
    )

    print("Gemini connected successfully!")
    print(response.text)

    print("\nToken Usage:")
    print(response.usage_metadata)


if __name__ == "__main__":
    main()