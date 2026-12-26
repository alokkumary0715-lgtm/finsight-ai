import json

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage,
)

from app.core.llm import get_llm
from app.core.logger import get_logger

from app.tools.market_tools import (
    fetch_stock_price,
    fetch_financial_statements,
    fetch_balance_sheet,
)

from app.tools.financial_tools import (
    calculate_revenue_growth,
    calculate_profit_margin,
    calculate_debt_to_equity,
)

from app.prompts.financial_prompt import (
    FINANCIAL_SYSTEM_PROMPT,
)

logger = get_logger(__name__)

# Step 1: Register available tools
tools = [
    calculate_revenue_growth,
    calculate_profit_margin,
    calculate_debt_to_equity,
    fetch_stock_price,
    fetch_financial_statements,
    fetch_balance_sheet,
]

# Step 2: Create tool registry
tool_registry = {
    tool.name: tool
    for tool in tools
}

# Step 3: Create financial agent
def run_financial_agent(
    user_query: str,
    max_iterations: int = 5,
) -> str:
    logger.info("Financial agent execution started")

    llm = get_llm()
    llm_with_tools = llm.bind_tools(tools)

    # Step 4: Initialize conversation
    messages = [
        SystemMessage(content=FINANCIAL_SYSTEM_PROMPT),
        HumanMessage(content=user_query),
    ]

    # Step 5: Agent execution loop
    for iteration in range(max_iterations):
        logger.info("Agent iteration: %s", iteration + 1)

        response = llm_with_tools.invoke(messages)
        messages.append(response)

        # Token usage tracking
        logger.info("Token usage: %s", response.usage_metadata)

        # Step 6: Check for final answer
        if not response.tool_calls:
            logger.info("Financial agent execution completed")
            return response.text

        # Step 7: Execute requested tools
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id = tool_call["id"]

            logger.info("Selected tool: %s", tool_name)

            selected_tool = tool_registry.get(tool_name)

            if selected_tool is None:
                logger.warning("Unknown tool requested: %s", tool_name)
                result = {
                    "success": False,
                    "tool": tool_name,
                    "error_type": "UNKNOWN_TOOL",
                    "message": "Error: Unknown tool.",
                }
            else:
                try:
                    result = selected_tool.invoke(tool_args)
                    logger.info("Tool execution successful: %s", tool_name)
                except ValueError as error:
                    logger.warning(
                        "Invalid input or unavailable data: %s",
                        tool_name,
                    )
                    result = {
                        "success": False,
                        "tool": tool_name,
                        "error_type": "DATA_UNAVAILABLE",
                        "message": str(error),
                    }
                except Exception as error:
                    logger.error(
                        "Tool failed: %s | Error: %s",
                        tool_name,
                        type(error).__name__,
                    )
                    result = {
                        "success": False,
                        "tool": tool_name,
                        "error_type": "TOOL_FAILURE",
                        "message": "The requested data is temporarily unavailable.",
                    }

            # Step 8: Send result back to LLM
            messages.append(
                ToolMessage(
                    content=json.dumps(result, ensure_ascii=False),
                    name=tool_name,
                    tool_call_id=tool_id,
                )
            )

    logger.error("Agent exceeded maximum iterations")
    raise RuntimeError("Agent exceeded maximum iterations.")