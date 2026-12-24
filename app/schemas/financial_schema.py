from pydantic import BaseModel, ConfigDict, Field


class FinancialRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    query: str = Field(
        ...,
        min_length=5,
        max_length=2000,
        description="Financial analysis question"
    )


class FinancialResponse(BaseModel):

    success: bool
    query: str
    answer: str