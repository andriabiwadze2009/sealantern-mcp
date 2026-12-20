
import os
import json
import urllib.request
from fastmcp import FastMCP
from fastmcp.server.auth import StaticTokenVerifier

PORT = int(os.environ.get("PORT", "10000"))
API_KEY = os.environ["PTERODACTYL_API_KEY"]
MCP_TOKEN = os.environ["MCP_ACCESS_TOKEN"]

auth = StaticTokenVerifier(
    tokens={
        MCP_TOKEN: {
            "client_id": "sealantern-client",
            "scopes": ["server:control"],
        }
    }
)

mcp = FastMCP("SeaLanternSMP", auth=auth)

SERVER_ID = "5f81ca7b"
PANEL_URL = "https://tickhosting.com"

def api_request(path, method="GET", data=None):
    request = urllib.request.Request(
        f"{PANEL_URL}/api/client{path}",
        data=json.dumps(data).encode() if data else None,
        method=method,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "Accept": "Application/vnd.pterodactyl.v1+json",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read().decode()

@mcp.tool()
def server_status() -> str:
    """Show Minecraft server status."""
    return api_request(f"/servers/{SERVER_ID}/resources")

@mcp.tool()
def server_power(action: str) -> str:
    """Start, stop, or restart the Minecraft server."""
    if action not in ("start", "stop", "restart"):
        return "Invalid action."
    return api_request(
        f"/servers/{SERVER_ID}/power",
        "POST",
        {"signal": action},
    )

@mcp.tool()
def console_command(command: str) -> str:
    """Send a command to the Minecraft server console."""
    return api_request(
        f"/servers/{SERVER_ID}/command",
        "POST",
        {"command": command},
    )

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=PORT)
