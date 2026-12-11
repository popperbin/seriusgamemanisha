"""Acceso remoto por HTTPS con autenticación por miembro y auditoría del autor.

Variables: ART_BRIDGE_AUTHORITY, ART_BRIDGE_PORT, ART_BRIDGE_CERT, ART_BRIDGE_KEY, ART_BRIDGE_DB y
ART_BRIDGE_TOKENS_FILE (JSON [{"name": "astra", "sha256": "<sha256 del token>"}], modo 600) o
ART_BRIDGE_TOKEN (un único token compartido, compatibilidad con ART-BRIDGE-01).
Los tokens nunca se guardan en claro en el servidor ni en GitHub.
"""
import hashlib
import json
import os
import secrets
import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.transport_security import TransportSecuritySettings  # noqa: E402
from starlette.responses import PlainTextResponse  # noqa: E402

from artbridge.service import current_actor  # noqa: E402
from server import mcp  # noqa: E402

MAX_BODY = 22_000_000


def load_tokens(env=None):
    env = os.environ if env is None else env
    path = env.get("ART_BRIDGE_TOKENS_FILE")
    if path:
        p = Path(path)
        if stat.S_IMODE(p.stat().st_mode) & 0o077:
            raise ValueError(f"{p} es legible por otros usuarios; chmod 600")
        entries = json.loads(p.read_text())
        tokens = {e["sha256"].lower(): e["name"] for e in entries}
        if not tokens or any(len(h) != 64 for h in tokens):
            raise ValueError("ART_BRIDGE_TOKENS_FILE requiere hashes sha256 de 64 caracteres")
        return tokens
    token = env.get("ART_BRIDGE_TOKEN", "")
    if len(token) < 32:
        raise ValueError("ART_BRIDGE_TOKEN requiere al menos 32 caracteres aleatorios (o usar ART_BRIDGE_TOKENS_FILE)")
    return {hashlib.sha256(token.encode()).hexdigest(): "compartido"}


def identify(header, tokens):
    if not header.startswith(b"Bearer "):
        return None
    digest = hashlib.sha256(header[7:]).hexdigest()
    found = None
    for h, name in tokens.items():  # comparación en tiempo constante contra todos
        if secrets.compare_digest(h, digest):
            found = name
    return found


def application(tokens, authority, service=None):
    mcp.settings.transport_security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True, allowed_hosts=[authority], allowed_origins=["https://" + authority])
    service = service or mcp.streamable_http_app()

    async def authenticated(scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope["headers"])
            who = identify(headers.get(b"authorization", b""), tokens)
            if who is None:
                return await PlainTextResponse("Unauthorized", status_code=401, headers={"WWW-Authenticate": "Bearer"})(scope, receive, send)
            if scope["method"] == "POST":
                size = headers.get(b"content-length", b"")
                if not size.isdigit() or int(size) > MAX_BODY:
                    return await PlainTextResponse("Length required or too large", status_code=413)(scope, receive, send)
            token = current_actor.set(who)
            try:
                return await service(scope, receive, send)
            finally:
                current_actor.reset(token)
        return await service(scope, receive, send)
    return authenticated


if __name__ == "__main__":
    import uvicorn
    from server import bridge
    bridge()
    for var in ("ART_BRIDGE_CERT", "ART_BRIDGE_KEY", "ART_BRIDGE_AUTHORITY"):
        if not os.environ.get(var):
            raise SystemExit(f"{var} es obligatorio: el modo remoto solo sirve HTTPS")
    uvicorn.run(application(load_tokens(), os.environ["ART_BRIDGE_AUTHORITY"]),
                host=os.getenv("ART_BRIDGE_HOST", "0.0.0.0"), port=int(os.getenv("ART_BRIDGE_PORT", "8765")),
                ssl_certfile=os.environ["ART_BRIDGE_CERT"], ssl_keyfile=os.environ["ART_BRIDGE_KEY"], proxy_headers=False)
