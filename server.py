"""
My MCP Server — apne AI Chat Studio app ke MCP connector ke liye.

Is version mein original 4 tools ke saath 50 additional utility tools
mcp-server/extra_mcp_tools.py se register hote hain.
"""

import os
import datetime

from mcp.server.fastmcp import FastMCP
from extra_mcp_tools import register_tools

mcp = FastMCP(
    "my-tools",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000)),
)


@mcp.tool()
def get_current_time() -> str:
    """Current date aur time (UTC) return karta hai."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


@mcp.tool()
def calculator(expression: str) -> str:
    """
    Ek math expression evaluate karta hai, jaise '12 * (3 + 4)'.
    Sirf numbers aur + - * / ( ) % allowed hain.
    """
    allowed = set("0123456789+-*/(). %")
    if not set(expression) <= allowed:
        return "Error: sirf numbers aur + - * / ( ) % allowed hain."
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


@mcp.tool()
def word_counter(text: str) -> str:
    """Diye gaye text mein words aur characters count karta hai."""
    words = len(text.split())
    chars = len(text)
    return f"Words: {words}, Characters: {chars}"


@mcp.tool()
def reverse_text(text: str) -> str:
    """Diya gaya text ulta (reverse) karke return karta hai."""
    return text[::-1]


# Register 50 additional tools after the FastMCP instance exists.
register_tools(mcp)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
