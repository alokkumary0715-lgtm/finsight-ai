import sys

from langchain_mcp_adapters.client import (
    MultiServerMCPClient
)

from app.core.logger import get_logger


logger = get_logger(__name__)


def get_mcp_client() -> MultiServerMCPClient:

    logger.info("Initializing MCP Client")

    client = MultiServerMCPClient(
        {
            "financial_server": {
                "command": sys.executable,
                "args": [
                    "-m",
                    "app.mcp_server.financial_server"
                ],
                "transport": "stdio"
            }
        }
    )

    return client