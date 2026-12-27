import time

from fastapi import APIRouter, HTTPException

from app.agents.mcp_financial_agent import (
    run_mcp_financial_agent
)

from app.schemas.financial_schema import (
    FinancialRequest,
    FinancialResponse
)

from app.core.logger import get_logger


logger = get_logger(__name__)


router = APIRouter(
    prefix="/api/v1/mcp",
    tags=["MCP Financial Agent"]
)


@router.post(
    "/analyze",
    response_model=FinancialResponse
)
async def analyze_with_mcp(
    request: FinancialRequest
):

    start_time = time.perf_counter()

    logger.info("MCP API request received")

    try:

        result = await run_mcp_financial_agent(
            user_query=request.query
        )

        return FinancialResponse(
            success=True,
            query=request.query,
            answer=result
        )

    except RuntimeError as error:

        logger.error(
            "MCP agent runtime failure: %s",
            type(error).__name__
        )

        raise HTTPException(
            status_code=503,
            detail="MCP agent could not complete analysis."
        ) from error

    except Exception as error:

        logger.error(
            "MCP API failure: %s",
            type(error).__name__
        )

        raise HTTPException(
            status_code=500,
            detail="Internal server error."
        ) from error

    finally:

        execution_time = time.perf_counter() - start_time

        logger.info(
            "MCP API execution time: %.2f seconds",
            execution_time
        )