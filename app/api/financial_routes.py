from fastapi import APIRouter, HTTPException

from app.agents.financial_agent import (
    run_financial_agent
)

from app.schemas.financial_schema import (
    FinancialRequest,
    FinancialResponse
)


router = APIRouter(
    prefix="/api/v1",
    tags=["Financial Agent"]
)


@router.post(
    "/analyze",
    response_model=FinancialResponse
)
def analyze_financial_data(
    request: FinancialRequest
):

    try:

        result = run_financial_agent(
            user_query=request.query
        )

        return FinancialResponse(
            success=True,
            query=request.query,
            answer=result
        )

    except RuntimeError as error:

        raise HTTPException(
            status_code=503,
            detail="Financial analysis could not be completed."
        ) from error

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail="Internal server error."
        ) from error