"""Etapa B: procesamiento controlado. Solo extracción de fondo, rejilla, transparencia binaria,
cuantización a los 12 tintes, pivote y escala entera. Nunca redimensiona para encajar."""
import numpy as np

from .imaging import ArtError, background_mask, decode_png, encode_png, master_measure, nearest_labels, palette, tolerances
from .validate import crop, labels_to_rgba, pool
from .imaging import feet


def stage_b(raw, box, scale, actor):
    tol = tolerances()
    cell = tol["celda"]
    if not isinstance(scale, int) or scale < 1:
        raise ArtError("La escala debe ser un entero positivo")
    rgba = crop(decode_png(raw), box)
    fg = ~background_mask(rgba)
    if not fg.any():
        raise ArtError("Silueta vacía")
    labels, _ = nearest_labels(rgba, palette(actor))
    native = pool(labels, fg, scale)
    on = native >= 0
    ys, xs = np.nonzero(on)
    native = native[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = native.shape
    if w > cell["ancho"] or h > cell["alto"]:
        raise ArtError(f"excede_celda: {w}×{h} a escala {scale}; no se reduce el personaje para encajarlo")
    # Registro: apoyo en la fila base y pie trasero sobre el del maestro.
    pies = feet(native >= 0, tol["pies"]["zona_filas"]) if h >= tol["pies"]["zona_filas"] else []
    target = master_measure(actor)["pies"][-1]
    x0 = int(round(target - pies[-1])) if pies else (cell["ancho"] - w) // 2
    y0 = cell["alto"] - h
    if x0 < 0 or x0 + w > cell["ancho"]:
        raise ArtError(f"excede_celda: con el pie trasero registrado la figura ocupa x {x0}..{x0 + w} en una celda de {cell['ancho']}")
    out = -np.ones((cell["alto"], cell["ancho"]), dtype=int)
    out[y0:, x0:x0 + w] = native
    report = {"escala_entera": scale, "registro": [x0, y0], "pie_trasero_destino": target,
              "operaciones": ["fondo", "rejilla", "alfa_binario", "cuantizacion_12", "pivote", "escala_entera"]}
    return encode_png(labels_to_rgba(out, palette(actor))), report
