import base64
import io
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

from artbridge import config as cfg  # noqa: E402
from artbridge.imaging import ROOT, decode_png, encode_png, metrics  # noqa: E402
from artbridge.service import Bridge  # noqa: E402

MASTER = ROOT / metrics()["confinado_maestro"]["ruta"]


def master():
    return decode_png(MASTER.read_bytes())


def to_png(rgba):
    return encode_png(rgba)


def sheet(rgba, scale=8, margin=4):
    """Original simulado: el fotograma ampliado ×scale sobre magenta, como entrega un generador."""
    h, w = rgba.shape[:2]
    big = np.repeat(np.repeat(rgba, scale, 0), scale, 1)
    out = np.zeros(((h + 2 * margin) * scale, (w + 2 * margin) * scale, 4), dtype=np.uint8)
    out[..., 0], out[..., 2], out[..., 3] = 255, 255, 255
    y0 = x0 = margin * scale
    region = out[y0:y0 + h * scale, x0:x0 + w * scale]
    on = big[..., 3] > 0
    region[on] = big[on]
    return to_png(out)


def b64(data):
    return base64.b64encode(data).decode()


@pytest.fixture
def bridge(tmp_path):
    env = {"ART_BRIDGE_DB": str(tmp_path / "bridge.sqlite")}
    return Bridge(cfg.load(env))


@pytest.fixture
def job(bridge):
    ident = bridge.prepare_generation("confinado_maestro", "flow-manual", "prompt de prueba")
    bridge.submit_generation(ident)
    return ident


def cell_sheet(rgba, scale=8):
    """Entrega en celda: 56×66 ampliado por un entero, sin márgenes."""
    return sheet(rgba, scale=scale, margin=0)
