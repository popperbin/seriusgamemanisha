"""Catálogo de fotogramas autorizados en este encargo. No incluye los 31/62 de producción."""
from .imaging import ArtError

FRAMES = {
    "confinado_maestro": {
        "confinado_reposo_01": {"tipo": "reposo", "fijo": True},
        "confinado_preparacion_01": {"tipo": "preparacion", "fijo": False},
        "confinado_ataque_contacto_01": {"tipo": "ataque_contacto", "fijo": False},
    },
}
ALIASES = {"reposo": "confinado_reposo_01", "preparacion": "confinado_preparacion_01",
           "contacto": "confinado_ataque_contacto_01"}
ORDER = ("confinado_reposo_01", "confinado_preparacion_01", "confinado_ataque_contacto_01")


def resolve(actor, pose):
    catalog = FRAMES.get(actor)
    if catalog is None:
        raise ArtError(f"{actor}: sin tolerancias registradas en ART-BRIDGE-02; no se admiten fotogramas")
    pose = ALIASES.get(pose, pose)
    if pose not in catalog:
        raise ArtError(f"Fotograma desconocido para {actor}: {pose}")
    if catalog[pose]["fijo"]:
        raise ArtError(f"{pose} es la referencia aprobada y no se regenera")
    return pose, catalog[pose]["tipo"]
