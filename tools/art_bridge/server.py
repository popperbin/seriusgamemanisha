"""Servidor MCP de MATNICHAN Art Bridge (ART-BRIDGE-02).

Conserva las nueve herramientas de ART-BRIDGE-01 y añade validación en tres etapas, historial,
idempotencia, cuotas, auditoría y recuperación. Por defecto escucha solo en 127.0.0.1.
"""
import sys
from pathlib import Path
from typing import Literal, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.fastmcp import FastMCP  # noqa: E402

from artbridge import config as cfg  # noqa: E402
from artbridge.service import Bridge  # noqa: E402

Actor = Literal["confinado_maestro", "cartografo_sur", "cartografo_este", "cartografo_norte"]
Provider = Literal["flow-manual", "imagegen-manual", "gemini-manual", "google-flow"]

mcp = FastMCP("MATNICHAN Art Bridge", host="127.0.0.1", port=8765, stateless_http=True, json_response=True)
_bridge = None


def bridge():
    global _bridge
    if _bridge is None:
        _bridge = Bridge(cfg.load())
    return _bridge


@mcp.tool()
def list_art_jobs() -> list[dict]:
    """Trabajos registrados, del más reciente al más antiguo."""
    return bridge().list_art_jobs()


@mcp.tool()
def get_character_master(actor: Actor) -> dict:
    """Maestro aprobado (PNG nativo y ×8 NEAREST), verificado por hash, con sus tolerancias."""
    return bridge().get_character_master(actor)


@mcp.tool()
def prepare_generation(actor: Actor, provider: Provider, prompt: str, idempotency_key: Optional[str] = None) -> str:
    """Registra un trabajo. Con idempotency_key, repetir la llamada devuelve el mismo trabajo."""
    return bridge().prepare_generation(actor, provider, prompt, idempotency_key)


@mcp.tool()
def submit_generation(job_id: str) -> dict:
    """Abre la entrega. En proveedores manuales devuelve las instrucciones para el operador."""
    return bridge().submit_generation(job_id)


@mcp.tool()
def get_generation_status(job_id: str) -> dict:
    """Estado, versión y veredicto de la última revisión de cada fotograma."""
    return bridge().get_generation_status(job_id)


@mcp.tool()
def import_generated_image(job_id: str, pose: str, png_base64: str, source: str,
                           crop: Optional[list[int]] = None, scale_reference: Optional[dict | str] = None,
                           declared_step: bool = False, idempotency_key: Optional[str] = None) -> dict:
    """Importa un original sin modificar y lo pasa por las etapas A (original), B (procesamiento
    controlado) y C (resultado). Cada importación crea una revisión nueva: nunca sobrescribe.
    scale_reference: 'celda', 'manometro' o {'box': [x0,y0,x1,y1]} con el reposo de la misma hoja."""
    return bridge().import_generated_image(job_id, pose, png_base64, source, crop, scale_reference, declared_step, idempotency_key)


@mcp.tool()
def validate_sprite(job_id: str, pose: str) -> dict:
    """Revalida la última revisión con la etapa C, sin volver a procesar el original."""
    return bridge().validate_sprite(job_id, pose)


@mcp.tool()
def build_sprite_atlas(job_id: str) -> dict:
    """Ensambla reposo aprobado + preparación + ataque de contacto si ambos pasaron A, B y C."""
    return bridge().build_sprite_atlas(job_id)


@mcp.tool()
def publish_art_candidate(job_id: str) -> dict:
    """ZIP de revisión con atlas, SpriteFrames, fotogramas, informes A/B/C y manifiesto. Queda en pending_mateo."""
    return bridge().publish_art_candidate(job_id)


@mcp.tool()
def get_art_tolerances() -> dict:
    """Tolerancias registradas en docs/art-bridge-02/tolerancias.json."""
    return bridge().get_art_tolerances()


@mcp.tool()
def get_frame_history(job_id: str, pose: str) -> list[dict]:
    """Historial inmutable de revisiones de un fotograma, con sus informes."""
    return bridge().get_frame_history(job_id, pose)


@mcp.tool()
def get_audit_log(limit: int = 50) -> dict:
    """Últimas operaciones y verificación de la cadena de auditoría."""
    return bridge().get_audit_log(limit)


@mcp.tool()
def get_quota_status() -> dict:
    """Autorizaciones, límites y consumo de proveedores automáticos."""
    return bridge().get_quota_status()


@mcp.tool()
def run_provider_generation(job_id: str, pose: str, crop: Optional[list[int]] = None,
                            scale_reference: Optional[dict | str] = None, idempotency_key: Optional[str] = None) -> dict:
    """Generación con un proveedor automático autorizado y con cuota. Se detiene ante RESOURCE_EXHAUSTED."""
    return bridge().run_provider_generation(job_id, pose, crop, scale_reference, idempotency_key)


@mcp.tool()
def recover_interrupted_jobs() -> list[str]:
    """Devuelve a entrega manual los trabajos cuya generación quedó interrumpida."""
    return bridge().recover_interrupted_jobs()


if __name__ == "__main__":
    bridge()  # falla al arrancar si la configuración es insegura
    mcp.run(transport="streamable-http")
