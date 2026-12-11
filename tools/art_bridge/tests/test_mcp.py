"""El servidor MCP expone las nueve herramientas de ART-BRIDGE-01 y las nuevas."""
import asyncio
import os

LEGACY = {"list_art_jobs", "get_character_master", "prepare_generation", "submit_generation", "get_generation_status",
          "import_generated_image", "validate_sprite", "build_sprite_atlas", "publish_art_candidate"}


def test_herramientas(tmp_path, monkeypatch):
    monkeypatch.setenv("ART_BRIDGE_DB", str(tmp_path / "mcp.sqlite"))
    import server
    server._bridge = None
    names = {t.name for t in asyncio.run(server.mcp.list_tools())}
    assert LEGACY <= names
    assert {"get_art_tolerances", "get_frame_history", "get_audit_log", "get_quota_status",
            "run_provider_generation", "recover_interrupted_jobs"} <= names
    res = asyncio.run(server.mcp.call_tool("prepare_generation", {"actor": "confinado_maestro", "provider": "flow-manual", "prompt": "p"}))
    assert res
