"""Autenticación del acceso remoto."""
import hashlib
import json
import os

import pytest
from starlette.testclient import TestClient

import remote
from artbridge.service import current_actor

TOKEN = "t" * 40


async def echo(scope, receive, send):
    from starlette.responses import PlainTextResponse
    await PlainTextResponse(current_actor.get())(scope, receive, send)


def client(tmp_path):
    f = tmp_path / "tokens.json"
    f.write_text(json.dumps([{"name": "astra", "sha256": hashlib.sha256(TOKEN.encode()).hexdigest()}]))
    os.chmod(f, 0o600)
    tokens = remote.load_tokens({"ART_BRIDGE_TOKENS_FILE": str(f)})
    return TestClient(remote.application(tokens, "bridge.example", service=echo), base_url="https://bridge.example")


def test_sin_token_401(tmp_path):
    assert client(tmp_path).post("/mcp", content=b"{}").status_code == 401


def test_token_erroneo_401(tmp_path):
    r = client(tmp_path).post("/mcp", content=b"{}", headers={"Authorization": "Bearer " + "x" * 40})
    assert r.status_code == 401


def test_token_valido_identifica_al_miembro(tmp_path):
    r = client(tmp_path).post("/mcp", content=b"{}", headers={"Authorization": "Bearer " + TOKEN})
    assert r.status_code == 200 and r.text == "astra"


def test_token_corto_y_archivo_abierto(tmp_path):
    with pytest.raises(ValueError):
        remote.load_tokens({"ART_BRIDGE_TOKEN": "corto"})
    f = tmp_path / "t.json"
    f.write_text("[]")
    os.chmod(f, 0o644)
    with pytest.raises(ValueError, match="chmod"):
        remote.load_tokens({"ART_BRIDGE_TOKENS_FILE": str(f)})
