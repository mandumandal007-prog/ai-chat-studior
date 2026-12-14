# My MCP Server

Free, hamesha-reachable MCP server — Render.com ke free tier par deploy karne ke liye ready.

## Deploy karna (GitHub ke bina, seedha)

1. [render.com](https://render.com) pe free account banao (GitHub/Google se sign up ho sakta hai)
2. Dashboard mein **New → Web Service**
3. "Deploy without Git" option choose karo (ya neeche GitHub wala tarika dekho)
4. Build command: `pip install -r requirements.txt`
5. Start command: `python server.py`
6. Plan: **Free**
7. Deploy dabao — 1-2 min mein URL milega: `https://my-mcp-server-xxxx.onrender.com`

## Deploy karna (GitHub se — recommended, auto-update ke liye)

1. In files (`server.py`, `requirements.txt`, `render.yaml`) ko ek naye GitHub repo mein push karo
2. Render dashboard → **New → Blueprint** → apna GitHub repo select karo
3. `render.yaml` khud sab kuch configure kar dega — bas **Apply** dabao
4. Deploy ho jaayega, URL milega

## Apne app mein connect karna

AI Chat Studio app kholo → **Connectors → MCP server** → URL daalo:

```
https://my-mcp-server-xxxx.onrender.com/mcp
```

Refresh karo — 4 tools dikhenge: `get_current_time`, `calculator`, `word_counter`, `reverse_text`.

## Important — Free tier ka ek sach

Render free tier **15 minute idle rehne ke baad server so jaata hai**. Agle request par
wapas uthne mein ~30-50 seconds lagte hain (ek baar). Iske baad normal speed se chalta hai.
Ye "free forever" hai bas thoda slow-start hota hai idle ke baad — personal use ke liye bilkul theek hai.

## Naya tool add karna

`server.py` mein neeche diya gaya example copy karo:

```python
@mcp.tool()
def my_tool(param1: str, param2: int = 0) -> str:
    """Yahan likho ye tool kya karta hai."""
    return f"Tumne diya: {param1}, {param2}"
```

Phir Render pe push/redeploy karo — naya tool automatically available ho jaayega.
