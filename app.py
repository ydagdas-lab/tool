"""ToolUniverse as a remote MCP server for Claude custom connectors.

Serves ToolUniverse in compact mode (a few meta-tools to find and run any of
its ~2,900 scientific tools) over streamable HTTP at /<MCP_PATH_SECRET>/mcp.
The secret path segment keeps the public URL from being guessable.
"""
import os

import uvicorn
from tooluniverse.smcp import SMCP

secret = os.environ.get("MCP_PATH_SECRET", "").strip("/")
if not secret:
    raise SystemExit("Set the MCP_PATH_SECRET secret before starting.")

server = SMCP(
    name="ToolUniverse",
    compact_mode=True,
    search_enabled=True,
    max_workers=int(os.environ.get("MAX_WORKERS", "5")),
)

app = server.http_app(path=f"/{secret}/mcp", stateless_http=True)


async def _healthz(request):
    from starlette.responses import PlainTextResponse

    return PlainTextResponse("ok")


app.add_route("/healthz", _healthz)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "7860")))
