# save this as generate_mcp_url.py and run it once
import os

from composio import Composio
from dotenv import load_dotenv

load_dotenv()

# Create Composio client with your API key
composio_client = Composio(api_key=os.getenv("COMPOSIO_API_KEY"))

# Create a Tool Router session for Gmail
# This generates a temporary MCP URL
session = composio_client.create(
    toolkits=["gmail"],  # Gmail is the toolkit you want[citation:1][citation:3]
    user_id="warren.pegg@gmail.com",  # Your email from Step 5[citation:1][citation:6]
)

# Print the MCP URL - this is what you'll use in your agent
print(f"COMPOSIO_MCP_URL={session.mcp.url}")
