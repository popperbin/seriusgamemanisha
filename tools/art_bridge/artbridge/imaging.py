"""Medición de fotogramas en la rejilla nativa. Solo lee: nunca modifica la imagen medida."""
import io
import json
from functools import lru_cache

import numpy as np
from PIL import Image, ImageColor

from . import ROOT

TOLERANCES_PATH = ROOT / "docs/art-bridge-02/tolerancias.json"
METRICS_PATH = ROOT / "docs/art-rev-02/sprint1/metricas_sprint1.json"


class ArtError(ValueError):
    """Entrada de arte rechazada con un motivo legible."""


@lru_cache(maxsize=None)
def tolerances():
    return json.loads(TOLERANCES_PATH.read_text())


@lru_cache(maxsize=None)
def metrics():
    return json.loads(METRICS_PATH.read_text())


def palette(actor):
    return np.array([ImageColor.getrgb(c) for c in metrics()[actor]["paleta_hex"]], dtype=int)


def hexes(actor):
    return [c.lower() for c in metrics()[actor]["paleta_hex"]]


def decode_png(raw, limit=8192):
    try:
        with Image.open(io.BytesIO(raw)) as im:
            if im.format not in ("PNG", "JPEG"):
                raise ArtError("Se admite PNG o JPEG")
            if im.width > limit or im.height > limit:
                raise ArtError("Imagen demasiado grande")
            return np.asarray(im.convert("RGBA")).copy()
    except ArtError:
        raise
    except Exception as exc:  # Pillow lanza varios tipos para datos corruptos
        raise ArtError(f"Imagen ilegible: {exc.__class__.__name__}") from None


def encode_png(rgba):
    buf = io.BytesIO()
    Image.fromarray(rgba.astype(np.uint8), "RGBA").save(buf, format="PNG")
    return buf.getvalue()


def background_mask(rgba):
    """Fondo: transparente o croma magenta, incluido el halo rosado típico de los generadores."""
    a = rgba.astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    chroma = (r > 140) & (b > 140) & (g < 0.62 * np.minimum(r, b))
    return (al < 128) | chroma


def nearest_labels(rgba, pal):
    """Índice del tinte más cercano y su distancia RGB, por píxel."""
    rgb = rgba[..., :3].astype(int)
    d = ((rgb[..., None, :] - pal[None, None, :, :]) ** 2).sum(-1)
    idx = d.argmin(-1)
    return idx, np.sqrt(np.take_along_axis(d, idx[..., None], -1)[..., 0])


def components(mask):
    """Componentes 4-conexas de una máscara pequeña (rejilla nativa)."""
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    out = []
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not seen[y, x]:
                stack, pts = [(y, x)], []
                seen[y, x] = True
                while stack:
                    cy, cx = stack.pop()
                    pts.append((cy, cx))
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True
                            stack.append((ny, nx))
                out.append(np.array(pts))
    return out


def feet(opaque, zone):
    """Pies: tramos de columnas ocupadas en las últimas `zone` filas. Devuelve centroides x de izquierda a derecha."""
    h = opaque.shape[0]
    band = opaque[h - zone:]
    cols = band.any(0)
    runs, start = [], None
    for x, on in enumerate(list(cols) + [False]):
        if on and start is None:
            start = x
        elif not on and start is not None:
            runs.append((start, x))
            start = None
    # fundir tramos separados por un solo píxel vacío
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] <= 1:
            merged[-1] = (merged[-1][0], r[1])
        else:
            merged.append(r)
    cents = []
    for a, b in merged:
        ys, xs = np.nonzero(band[:, a:b])
        cents.append(float(xs.mean() + a))
    return cents


def measure(rgba, actor):
    """Métricas de un fotograma RGBA en rejilla nativa. Puro: no altera `rgba`."""
    tol = tolerances()
    pal_hex = hexes(actor)
    alpha = rgba[..., 3]
    opaque = alpha > 0
    h, w = opaque.shape
    out = {"dimensiones": [int(w), int(h)], "alfa": sorted(int(v) for v in np.unique(alpha))}
    if not opaque.any():
        return {**out, "vacio": True}
    ys, xs = np.nonzero(opaque)
    colors = ["#%02x%02x%02x" % tuple(int(c) for c in rgba[y, x, :3]) for y, x in zip(ys, xs)]
    used = {}
    for c in colors:
        used[c] = used.get(c, 0) + 1
    fuera = {c: n for c, n in used.items() if c not in pal_hex}
    anchors = {}
    for name, spec in tol["anclas"].items():
        if isinstance(spec, dict) and "colores" in spec:
            anchors[name] = sum(used.get(c.lower(), 0) for c in spec["colores"])
    # manómetro: componente marfil situada más a la derecha (va a la espalda, el actor mira a la izquierda)
    marfil = np.zeros_like(opaque)
    for c in tol["anclas"]["manometro_marfil"]["colores"]:
        rgb = ImageColor.getrgb(c)
        marfil |= opaque & (rgba[..., 0] == rgb[0]) & (rgba[..., 1] == rgb[1]) & (rgba[..., 2] == rgb[2])
    comps = [p for p in components(marfil) if len(p) >= 8]
    dial = None
    if comps:
        best = max(comps, key=lambda p: p[:, 1].mean())
        dial = {"ancho": int(best[:, 1].max() - best[:, 1].min() + 1), "alto": int(best[:, 0].max() - best[:, 0].min() + 1),
                "centro": [float(best[:, 1].mean()), float(best[:, 0].mean())]}
    eye = tol["anclas"]["ojo"]["colores"][0].lower()
    eye_pts = [(x, y) for (y, x), c in zip(zip(ys, xs), colors) if c == eye]
    return {
        **out,
        "vacio": False,
        "bbox": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
        "alto": int(ys.max() - ys.min() + 1),
        "ancho": int(xs.max() - xs.min() + 1),
        "fila_base": int(ys.max()),
        "masa": int(opaque.sum()),
        "centro_masa_x": float(xs.mean()),
        "tintes_usados": len(used) - len(fuera),
        "fuera_de_paleta": fuera,
        "anclas": anchors,
        "manometro": dial,
        "ojo_px": len(eye_pts),
        "ojo_x": float(np.mean([p[0] for p in eye_pts])) if eye_pts else None,
        "pies": feet(opaque, tol["pies"]["zona_filas"]),
        "toca_borde": bool(opaque[:, 0].any() or opaque[:, -1].any() or opaque[0].any()),
    }


def load_rgba(path):
    return decode_png((ROOT / path).read_bytes())


@lru_cache(maxsize=None)
def master_measure(actor="confinado_maestro"):
    return measure(load_rgba(metrics()[actor]["ruta"]), actor)


def iou(a, b):
    a, b = a[..., 3] > 0, b[..., 3] > 0
    return float((a & b).sum() / max(1, (a | b).sum()))
