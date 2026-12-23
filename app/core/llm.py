from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings


def get_llm() -> ChatGoogleGenerativeAI:

    llm = ChatGoogleGenerativeAI(
        model=settings.GEMINI_MODEL,
        api_key=settings.GEMINI_API_KEY.get_secret_value(),
        max_retries=2,
        timeout=60
    )

    return llm