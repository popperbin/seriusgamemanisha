"""Proveedores de generación, separados del procesamiento y de la validación de arte.

Un proveedor solo entrega PNG originales. No recorta, no normaliza y no aprueba.
"""
import datetime as dt


class ProviderError(RuntimeError):
    pass


class ResourceExhausted(ProviderError):
    """El proveedor informó RESOURCE_EXHAUSTED: se detiene de inmediato y no se reintenta."""


class NotAuthorized(ProviderError):
    pass


class ManualProvider:
    """Intercambio manual: el operador genera en el producto autorizado y sube el PNG original."""
    automatic = False

    def __init__(self, name, product):
        self.name, self.product = name, product

    def instructions(self, job):
        return {"provider": self.name, "producto": self.product, "prompt": job["prompt"], "master": job["actor"],
                "instruction": "Generar en el producto autorizado con el maestro ×8 de referencia; subir el PNG original "
                               "sin reescalar ni recortar con import_generated_image e indicar el recorte y su procedencia."}


class MockProvider:
    """Proveedor simulado para pruebas: sin red ni consumo real."""
    automatic = True
    name = "mock"

    def __init__(self, images=None, fail_with=None):
        self.images, self.fail_with, self.calls = list(images or []), fail_with, 0

    def generate(self, job):
        self.calls += 1
        if self.fail_with:
            raise self.fail_with
        if not self.images:
            raise ProviderError("Sin imágenes simuladas")
        return self.images.pop(0)


class GoogleFlowAdapter:
    """Adaptador opcional para Google Flow. Deshabilitado.

    No hay API pública documentada de Flow para generar y descargar imágenes (revisado el 11-dic-2026),
    y el código mcp_google_flow de Antigravity no se ha entregado al repositorio. Este adaptador no usa
    endpoints privados, cookies ni automatización del navegador: hasta que exista una vía oficial y una
    autorización explícita, Flow se usa por intercambio manual (flow-manual).
    """
    automatic = True
    name = "google-flow"

    def generate(self, job):
        raise NotAuthorized("Google Flow no tiene una vía de automatización autorizada; usar flow-manual")


MANUAL = {
    "flow-manual": ManualProvider("flow-manual", "Google Flow (web, cuenta del operador)"),
    "imagegen-manual": ManualProvider("imagegen-manual", "ImageGen (cliente autorizado)"),
    "gemini-manual": ManualProvider("gemini-manual", "Gemini app (cuenta del operador)"),
}


def today():
    return dt.datetime.now(dt.timezone.utc).date().isoformat()
