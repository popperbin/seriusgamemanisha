"""Serve the same MCP endpoint over TLS on an already authorized host."""
import os
import secrets

import uvicorn
from mcp.server.transport_security import TransportSecuritySettings
from starlette.responses import PlainTextResponse

from server import mcp


def application(token, authority):
    if len(token) < 32:
        raise ValueError("ART_BRIDGE_TOKEN requiere al menos 32 caracteres aleatorios")
    expected = ("Bearer " + token).encode()
    mcp.settings.transport_security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True, allowed_hosts=[authority],
        allowed_origins=["https://" + authority])
    service = mcp.streamable_http_app()

    async def authenticated(scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope["headers"])
            if not secrets.compare_digest(headers.get(b"authorization", b""), expected):
                return await PlainTextResponse("Unauthorized", status_code=401,
                    headers={"WWW-Authenticate":"Bearer"})(scope, receive, send)
            if scope["method"] == "POST":
                size = headers.get(b"content-length", b"")
                if not size.isdigit() or int(size) > 4_100_000:
                    return await PlainTextResponse("Length required or too large",status_code=413)(scope,receive,send)
        return await service(scope, receive, send)
    return authenticated


if __name__ == "__main__":
    uvicorn.run(application(os.environ["ART_BRIDGE_TOKEN"],os.environ["ART_BRIDGE_AUTHORITY"]),
        host="0.0.0.0",port=int(os.getenv("ART_BRIDGE_PORT","8765")),
        ssl_certfile=os.environ["ART_BRIDGE_CERT"],ssl_keyfile=os.environ["ART_BRIDGE_KEY"],
        proxy_headers=False)
