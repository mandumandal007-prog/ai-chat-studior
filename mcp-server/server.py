"""
My MCP Server — apne AI Chat Studio app ke MCP connector ke liye.

Naya tool add karna ho toh neeche jaise hi ek naya function likho aur
@mcp.tool() decorator laga do. Docstring hi model ko tool ka description
dikhta hai, isliye usko clearly likhna.
"""

import os
import datetime

from mcp.server.fastmcp import FastMCP

# Render/Railway jaise hosts PORT env variable dete hain — isliye
# port fixed na likh ke environment se le rahe hain. host aur port
# FastMCP ke constructor mein jaate hain, run() mein nahi.
mcp = FastMCP(
    "my-tools",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000)),
)


@mcp.tool()
def get_current_time() -> str:
    """Current date aur time (UTC) return karta hai."""
    return datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")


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


# --------------------------------------------------------------------
# Naya tool chahiye? Yahan ek example — isko copy karke apna banao:
#
# @mcp.tool()
# def my_tool(param1: str, param2: int = 0) -> str:
#     """Yahan likho ye tool kya karta hai — model isi se samjhega."""
#     return f"Tumne diya: {param1}, {param2}"
# --------------------------------------------------------------------


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
