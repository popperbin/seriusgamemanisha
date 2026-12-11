"""Etapas A, B y C con casos negativos: el sistema rechaza, no se limita a normalizar."""
import numpy as np

from artbridge.process import stage_b
from artbridge.validate import blocking, stage_a, stage_c
from conftest import master, sheet, to_png

A = "confinado_maestro"


def codes(report):
    return {d["codigo"] for d in blocking(report)}


def shift(rgba, dx=0, dy=0):
    out = np.zeros_like(rgba)
    h, w = rgba.shape[:2]
    ys, xs = np.nonzero(rgba[..., 3])
    ny, nx = ys + dy, xs + dx
    ok = (ny >= 0) & (ny < h) & (nx >= 0) & (nx < w)
    out[ny[ok], nx[ok]] = rgba[ys[ok], xs[ok]]
    return out


def test_maestro_pasa_c_como_reposo():
    assert blocking(stage_c(to_png(master()), "reposo", A)) == []


def test_ciclo_abc_reproduce_el_maestro():
    raw = sheet(master())
    a = stage_a(raw, None, 8, "preparacion", A)
    assert blocking(a) == []
    png, rep = stage_b(raw, None, 8, A)
    assert rep["escala_entera"] == 8
    assert np.array_equal(np.asarray(__import__("artbridge.imaging", fromlist=["x"]).decode_png(png)), master())
    assert blocking(stage_c(png, "preparacion", A)) == []


def test_personaje_demasiado_pequeno():
    m = master()
    small = m[::4, ::4]  # 14×17 dentro de la celda
    frame = np.zeros_like(m)
    frame[66 - small.shape[0]:, 20:20 + small.shape[1]] = small
    assert "personaje_pequeno" in codes(stage_c(to_png(frame), "preparacion", A))
    # también en el original: hoja con la figura reducida a la mitad del alto esperado
    assert "personaje_pequeno" in codes(stage_a(sheet(m, scale=4), None, 8, "preparacion", A))


def test_silueta_cambiada():
    m = master()
    blob = m.copy()
    on = blob[..., 3] > 0
    blob[on, :3] = (0x23, 0x1b, 0x1c)  # misma silueta, sin accesorios ni ojo
    c = codes(stage_c(to_png(blob), "preparacion", A))
    assert {"accesorio_alterado"} <= c
    fat = m.copy()
    fat[20:66, 2:54, :3] = (0x60, 0x5e, 0x4a)
    fat[20:66, 2:54, 3] = 255
    assert "silueta_cambiada" in codes(stage_c(to_png(fat), "preparacion", A))


def test_orientacion_invertida():
    flipped = master()[:, ::-1].copy()
    assert "orientacion" in codes(stage_c(to_png(flipped), "preparacion", A))


def test_pivote_incorrecto():
    assert "pivote" in codes(stage_c(to_png(shift(master(), dy=-3)), "preparacion", A))


def test_pies_desplazados():
    assert "pies_desplazados" in codes(stage_c(to_png(shift(master(), dx=-4)), "preparacion", A))
    # paso declarado solo amplía el margen del pie delantero, nunca el del trasero
    assert "pies_desplazados" in codes(stage_c(to_png(shift(master(), dx=-4)), "ataque_contacto", A, declared_step=True))


def test_accesorio_alterado_manometro():
    m = master()
    for c in ((0xea, 0xd6, 0xa8), (0xc2, 0xb2, 0x9e)):
        sel = (m[..., 0] == c[0]) & (m[..., 1] == c[1]) & (m[..., 2] == c[2]) & (np.arange(56)[None, :] > 30)
        m[sel, :3] = (0x80, 0x7e, 0x62)
    assert "accesorio_alterado" in codes(stage_c(to_png(m), "preparacion", A))


def test_color_no_autorizado():
    m = master()
    m[40, 30] = (255, 0, 0, 255)
    assert "color_no_autorizado" in codes(stage_c(to_png(m), "preparacion", A))


def test_transparencia_incorrecta():
    m = master()
    m[40, 30, 3] = 128
    assert "transparencia" in codes(stage_c(to_png(m), "preparacion", A))
    gray = np.full((528, 448, 4), 90, dtype=np.uint8)
    gray[..., 3] = 255
    assert codes(stage_a(to_png(gray), None, 8, "preparacion", A)) & {"fondo_no_separable", "silueta_cortada"}


def test_dimensiones():
    m = np.zeros((70, 56, 4), dtype=np.uint8)
    m[4:] = master()
    assert "dimensiones" in codes(stage_c(to_png(m), "preparacion", A))


def test_excede_celda_no_reduce():
    m = master()
    wide = np.zeros((66, 80, 4), dtype=np.uint8)
    wide[:, 24:] = m
    wide[30:34, 0:26] = m[30:34, 20:46]  # brazo extendido fuera de la celda
    raw = sheet(wide)
    assert "excede_celda" in codes(stage_a(raw, None, 8, "ataque_contacto", A))
    try:
        stage_b(raw, None, 8, A)
    except ValueError as exc:
        assert "excede_celda" in str(exc)
    else:
        raise AssertionError("B debía rechazar en lugar de reducir")


def test_c_no_es_circular():
    """Un resultado que B produciría igual dos veces sigue suspendiendo C si no cumple."""
    small = sheet(master()[::2, ::2], scale=8)
    png, _ = stage_b(small, None, 8, A)
    assert png == stage_b(small, None, 8, A)[0]
    assert "personaje_pequeno" in codes(stage_c(png, "preparacion", A))
