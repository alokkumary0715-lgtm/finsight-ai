from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from app.core.llm import get_llm

from app.tools.financial_tools import (
    calculate_revenue_growth,
    calculate_profit_margin,
    calculate_debt_to_equity
)

from app.prompts.financial_prompt import (
    FINANCIAL_SYSTEM_PROMPT
)


# Step 1: Register available tools

tools = [
    calculate_revenue_growth,
    calculate_profit_margin,
    calculate_debt_to_equity
]


# Step 2: Create tool registry

tool_registry = {
    tool.name: tool
    for tool in tools
}


# Step 3: Create financial agent

def run_financial_agent(
    user_query: str,
    max_iterations: int = 5
) -> str:

    llm = get_llm()

    llm_with_tools = llm.bind_tools(tools)

    # Step 4: Initialize conversation

    messages = [
        SystemMessage(
            content=FINANCIAL_SYSTEM_PROMPT
        ),
        HumanMessage(
            content=user_query
        )
    ]

    # Step 5: Agent execution loop

    for iteration in range(max_iterations):

        print(f"\nIteration: {iteration + 1}")

        response = llm_with_tools.invoke(messages)

        messages.append(response)

        # Step 6: Check for final answer

        if not response.tool_calls:
            return response.text

        # Step 7: Execute requested tools

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id = tool_call["id"]

            print(f"Selected Tool: {tool_name}")
            print(f"Arguments: {tool_args}")

            selected_tool = tool_registry.get(tool_name)

            if selected_tool is None:

                result = "Error: Unknown tool."

            else:

                try:
                    result = selected_tool.invoke(tool_args)

                except ValueError as error:
                    result = f"Invalid input: {error}"

            print(f"Tool Result: {result}")

            # Step 8: Send result back to LLM

            messages.append(
                ToolMessage(
                    content=str(result),
                    name=tool_name,
                    tool_call_id=tool_id
                )
            )

    raise RuntimeError(
    "Agent exceeded maximum iterations."
)