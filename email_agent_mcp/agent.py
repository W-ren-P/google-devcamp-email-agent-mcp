import os

from composio import Composio
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_toolset import (
    MCPToolset,
    StreamableHTTPConnectionParams,
)

load_dotenv()

# Generate the MCP session
composio_client = Composio(api_key=os.getenv("COMPOSIO_API_KEY"))
session = composio_client.create(
    toolkits=["gmail"], user_id=os.getenv("COMPOSIO_USER_ID")
)

# The MCP URL from your session - DO NOT open this in a browser
mcp_url = (
    session.mcp.url
)  # Looks like: https://backend.composio.dev/tool_router/trs_xxx/mcp

# Create MCP toolset - this sends POST requests (correct method)
gmail_mcp_toolset = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url=mcp_url,  # Used here, not in your browser
        headers={
            "x-api-key": os.getenv("COMPOSIO_API_KEY")  # Required header
        },
    ),
)

# Create the email agent
email_agent = Agent(
    name="email_agent",
    # model="gemini-2.5-flash",
    model="gemini-2.0-flash",
    description="Gmail assistant that can read, search, and draft emails",
    tools=[gmail_mcp_toolset],
    instruction="""
    You are a helpful email assistant.
    You can help users read, search, draft, and organize their Gmail.
    Always ask for confirmation before sending emails.
    """,
)

root_agent = email_agent
