
import os
import json
import urllib.request
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("SeaLanternSMP")

PANEL_URL = "https://tickhosting.com"
API_KEY = os.environ["PTERODACTYL_API_KEY"]
SERVER_ID = "5f81ca7b"

def api_request(path, method="GET", data=None):
    url = f"{PANEL_URL}/api/client{path}"
    body = json.dumps(data).encode() if data else None
    request = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "Accept": "Application/vnd.pterodactyl.v1+json"
        }
    )
    with urllib.request.urlopen(request) as response:
        return response.read().decode()

@mcp.tool()
def server_status() -> str:
    """Show Minecraft server status."""
    return api_request(f"/servers/{SERVER_ID}/resources")

@mcp.tool()
def server_power(action: str) -> str:
    """Start, stop, or restart the Minecraft server."""
    if action not in ("start", "stop", "restart"):
        return "Use start, stop, or restart."
    return api_request(
        f"/servers/{SERVER_ID}/power",
        "POST",
        {"signal": action}
    )

@mcp.tool()
def console_command(command: str) -> str:
    """Send a command to the Minecraft server console."""
    return api_request(
        f"/servers/{SERVER_ID}/command",
        "POST",
        {"command": command}
    )

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
