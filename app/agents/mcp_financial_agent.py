from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from langchain_mcp_adapters.tools import (
    load_mcp_tools
)

from app.core.llm import get_llm
from app.core.logger import get_logger

from app.mcp_client.mcp_manager import (
    get_mcp_client
)

from app.prompts.financial_prompt import (
    FINANCIAL_SYSTEM_PROMPT
)


logger = get_logger(__name__)


async def run_mcp_financial_agent(
    user_query: str,
    max_iterations: int = 5
) -> str:

    logger.info("MCP Financial Agent Started")

    # Step 1: Initialize Gemini

    llm = get_llm()

    # Step 2: Initialize MCP Client

    client = get_mcp_client()

    # Step 3: Create persistent session
    # for the current agent execution

    async with client.session(
        "financial_server"
    ) as session:

        # Step 4: Discover MCP tools

        tools = await load_mcp_tools(session)

        logger.info(
            "Total MCP tools discovered: %s",
            len(tools)
        )

        # Step 5: Create dynamic tool registry

        tool_registry = {
            tool.name: tool
            for tool in tools
        }

        logger.info(
            "Available MCP tools: %s",
            list(tool_registry.keys())
        )

        # Step 6: Bind tools to Gemini

        llm_with_tools = llm.bind_tools(tools)

        # Step 7: Initialize messages

        messages = [
            SystemMessage(
                content=FINANCIAL_SYSTEM_PROMPT
            ),
            HumanMessage(
                content=user_query
            )
        ]

        # Step 8: Agent execution loop

        for iteration in range(max_iterations):

            logger.info(
                "Agent iteration: %s",
                iteration + 1
            )

            response = await llm_with_tools.ainvoke(
                messages
            )

            messages.append(response)

            logger.info(
                "Token usage: %s",
                response.usage_metadata
            )

            # Step 9: Final answer

            if not response.tool_calls:

                logger.info(
                    "MCP agent completed successfully"
                )

                return response.text

            # Step 10: Execute MCP tools

            for tool_call in response.tool_calls:

                tool_name = tool_call["name"]
                tool_id = tool_call["id"]

                logger.info(
                    "Selected MCP tool: %s",
                    tool_name
                )

                selected_tool = tool_registry.get(
                    tool_name
                )

                if selected_tool is None:

                    messages.append(
                        ToolMessage(
                            content="Unknown tool requested.",
                            tool_call_id=tool_id,
                            name=tool_name,
                            status="error"
                        )
                    )

                    continue

                try:

                    tool_message = await selected_tool.ainvoke(
                        tool_call
                    )

                    messages.append(tool_message)

                    logger.info(
                        "MCP tool completed: %s | Status: %s",
                        tool_name,
                        tool_message.status
                    )

                except Exception as error:

                    logger.error(
                        "MCP tool failed: %s | %s",
                        tool_name,
                        type(error).__name__
                    )

                    messages.append(
                        ToolMessage(
                            content=(
                                "Tool execution failed. "
                                "Do not invent unavailable data."
                            ),
                            tool_call_id=tool_id,
                            name=tool_name,
                            status="error"
                        )
                    )

    raise RuntimeError(
        "Agent exceeded maximum iterations."
    )