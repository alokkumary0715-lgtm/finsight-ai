import sys

from langchain_mcp_adapters.client import (
    MultiServerMCPClient
)

from app.core.config import settings
from app.core.logger import get_logger


logger = get_logger(__name__)


def get_mcp_client() -> MultiServerMCPClient:

    logger.info(
        "Initializing MCP client with transport: %s",
        settings.MCP_TRANSPORT
    )

    if settings.MCP_TRANSPORT == "stdio":

        server_config = {
            "command": sys.executable,
            "args": [
                "-m",
                "app.mcp_server.financial_server"
            ],
            "transport": "stdio"
        }

    else:

        server_config = {
            "url": settings.MCP_SERVER_URL,
            "transport": "streamable_http"
        }

    client = MultiServerMCPClient(
        {
            "financial_server": server_config
        }
    )

    return client