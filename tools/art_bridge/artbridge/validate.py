"""Validación independiente en tres etapas.

A mide el original tal como llegó. B (process.py) solo extrae fondo, alinea rejilla, cuantiza,
fija pivote y aplica escala entera. C mide el resultado contra el maestro, la referencia DIR-02
y las tolerancias registradas. C nunca vuelve a ejecutar B: no hay validación circular.
"""
import numpy as np

from .imaging import (ArtError, background_mask, decode_png, iou, load_rgba, master_measure, measure,
                      metrics, nearest_labels, palette, tolerances)


def defect(code, detail, severity="bloqueante"):
    return {"codigo": code, "severidad": severity, "detalle": detail}


def in_range(value, bounds):
    return bounds[0] <= value <= bounds[1]


def pixel_run_mode(labels, fg):
    """Densidad: longitud de tramo de color más frecuente (≥2) en filas y columnas del original."""
    lab = np.where(fg, labels, -1)
    hist = np.zeros(64, dtype=int)
    for m in (lab, lab.T):
        change = np.ones(m.shape, dtype=bool)
        change[:, 1:] = m[:, 1:] != m[:, :-1]
        for row, ch in zip(m, change):
            starts = np.flatnonzero(ch)
            lengths = np.diff(np.append(starts, len(row)))
            keep = (row[starts] >= 0) & (lengths >= 2) & (lengths < 64)
            np.add.at(hist, lengths[keep], 1)
    return int(hist.argmax()) if hist.any() else 0


def pool(labels, fg, scale):
    """Moda por bloque de `scale`×`scale`, con fase y alineada al apoyo inferior. Devuelve índices (-1 = fondo)."""
    h, w = labels.shape
    ys, _ = np.nonzero(fg)
    py = (int(ys.max()) + 1) % scale
    lab = np.where(fg, labels, 12)  # clase 12 = fondo
    best = None
    for px in range(scale):
        sub = lab[py:, px:]
        hh, ww = (sub.shape[0] // scale) * scale, (sub.shape[1] // scale) * scale
        blocks = sub[:hh, :ww].reshape(hh // scale, scale, ww // scale, scale).transpose(0, 2, 1, 3).reshape(hh // scale, ww // scale, -1)
        counts = np.stack([(blocks == k).sum(-1) for k in range(13)], -1)
        purity = counts.max(-1).sum()
        if best is None or purity > best[0]:
            best = (purity, counts)
    counts = best[1]
    out = counts[..., :12].argmax(-1)
    out[counts[..., 12] * 2 >= scale * scale] = -1
    return out


def labels_to_rgba(native, pal):
    h, w = native.shape
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    on = native >= 0
    rgba[on, :3] = pal[native[on]]
    rgba[on, 3] = 255
    return rgba


def crop(rgba, box):
    if box is None:
        return rgba
    x0, y0, x1, y1 = (int(v) for v in box)
    h, w = rgba.shape[:2]
    if not (0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h):
        raise ArtError("Recorte fuera de la imagen")
    return rgba[y0:y1, x0:x1]


def scale_from_reference(raw, box, actor):
    """Escala entera común de una hoja: reposo de la misma hoja frente al alto del maestro."""
    rgba = crop(decode_png(raw), box)
    fg = ~background_mask(rgba)
    if not fg.any():
        raise ArtError("La referencia de escala está vacía")
    ys, _ = np.nonzero(fg)
    exact = (ys.max() - ys.min() + 1) / master_measure(actor)["alto"]
    s = max(1, round(exact))
    return s, float(exact)


def scale_from_dial(raw, box, actor, candidates=range(2, 33)):
    """Escala entera cuyo manómetro reducido mide lo mismo que el del maestro."""
    rgba = crop(decode_png(raw), box)
    fg = ~background_mask(rgba)
    labels, _ = nearest_labels(rgba, palette(actor))
    target = master_measure(actor)["manometro"]["ancho"]
    best = None
    for s in candidates:
        if min(fg.shape) // s < 8:
            break
        view = measure(labels_to_rgba(pool(labels, fg, s), palette(actor)), actor)
        dial = view.get("manometro")
        if dial:
            err = abs(dial["ancho"] / target - 1)
            if best is None or err < best[1]:
                best = (s, err)
    if best is None:
        raise ArtError("No se encontró el manómetro para fijar la escala")
    return best[0], best[1]


def stage_a(raw, box, scale, pose_type, actor, reference_height_src=None):
    """Etapa A: el original sin modificar. Devuelve medidas y defectos; no produce imagen."""
    tol = tolerances()
    cell = tol["celda"]
    rgba = crop(decode_png(raw), box)
    bg = background_mask(rgba)
    fg = ~bg
    medidas = {"recorte": list(box) if box else None, "tamano_original": [int(rgba.shape[1]), int(rgba.shape[0])],
               "escala_entera": scale}
    defects = []
    if not fg.any():
        return {"medidas": medidas, "defectos": [defect("silueta_vacia", "No hay figura sobre el fondo")]}
    if bg.mean() < 0.05:
        defects.append(defect("fondo_no_separable", "Sin transparencia ni croma magenta alrededor de la figura"))
    edge = fg[0].any() or fg[:, 0].any() or fg[:, -1].any()  # la base puede tocar: es la línea de apoyo
    if edge and bg.mean() >= 0.05:
        defects.append(defect("silueta_cortada", "La figura toca el borde del recorte"))
    ys, xs = np.nonzero(fg)
    h_src, w_src = int(ys.max() - ys.min() + 1), int(xs.max() - xs.min() + 1)
    labels, dist = nearest_labels(rgba, palette(actor))
    k = pixel_run_mode(labels, fg)
    m = master_measure(actor)
    ref_h = reference_height_src or h_src
    medidas.update(alto_original=h_src, ancho_original=w_src, densidad_px=k,
                   densidad_detalle=round((ref_h / k) / m["alto"], 3) if k else None)
    if k < 3:  # ruido de compresión JPEG: el tramo dominante no es el píxel del dibujo
        medidas["densidad_detalle"] = None
        defects.append(defect("densidad_indeterminada", "No se distingue la rejilla del dibujo (posible compresión JPEG)", "aviso"))
    elif not in_range(medidas["densidad_detalle"], tol["original"]["densidad_detalle_aviso"]):
        defects.append(defect("densidad_distinta", f"El original dibuja {medidas['densidad_detalle']}× el detalle del maestro; "
                              "la reducción entera perderá o engrosará píxeles", "aviso"))
    drift = float((dist[fg] > tol["original"]["deriva_cromatica_dist_rgb"]).mean())
    medidas["deriva_cromatica"] = round(drift, 4)
    if drift > tol["original"]["deriva_cromatica_fraccion_max"]:
        defects.append(defect("deriva_cromatica", f"{drift:.0%} de la figura se aleja de los 12 tintes del maestro"))
    # halo: píxeles de figura junto al fondo con tinte rosado (mezcla con el croma)
    border = fg & (np.roll(bg, 1, 0) | np.roll(bg, -1, 0) | np.roll(bg, 1, 1) | np.roll(bg, -1, 1))
    a = rgba.astype(int)
    pink = (a[..., 0] > 120) & (a[..., 2] > 100) & (a[..., 1] < 0.75 * np.minimum(a[..., 0], a[..., 2]))
    halo = float((border & pink).sum() / max(1, border.sum()))
    medidas["halo_croma"] = round(halo, 4)
    if halo > tol["original"]["halo_chroma_fraccion_max"]:
        defects.append(defect("halo_croma", f"{halo:.0%} del contorno mezcla magenta", "aviso"))
    if not scale:
        defects.append(defect("escala_desconocida", "Sin escala común para medir proporciones"))
        return {"medidas": medidas, "defectos": defects}
    h_nat, w_nat = h_src / scale, w_src / scale
    ratio = h_nat / m["alto"]
    medidas.update(alto_nativo=round(h_nat, 2), ancho_nativo=round(w_nat, 2), altura_vs_maestro=round(ratio, 3))
    bounds = tol["altura_vs_maestro"][pose_type]
    if ratio < bounds[0]:
        defects.append(defect("personaje_pequeno", f"Alto {ratio:.2f}× el maestro, mínimo {bounds[0]}"))
    elif ratio > bounds[1]:
        defects.append(defect("personaje_grande", f"Alto {ratio:.2f}× el maestro, máximo {bounds[1]}"))
    if w_nat > cell["ancho"] or h_nat > cell["alto"]:
        defects.append(defect("excede_celda", f"A escala común mide {w_nat:.1f}×{h_nat:.1f} y la celda es "
                              f"{cell['ancho']}×{cell['alto']}; no se reduce el personaje para encajarlo"))
    view = measure(labels_to_rgba(pool(labels, fg, scale), palette(actor)), actor)
    medidas["vista_analisis"] = {k2: view[k2] for k2 in ("alto", "ancho", "masa", "anclas", "manometro", "ojo_px", "pies")}
    defects += anatomy(view, m, pose_type, stage="A")
    return {"medidas": medidas, "defectos": defects}


def anatomy(view, m, pose_type, stage):
    """Comprobaciones de identidad comunes a A (vista de análisis) y C (resultado)."""
    tol = tolerances()
    out = []
    mass = view["masa"] / m["masa"]
    if not in_range(mass, tol["masa_vs_maestro"]):
        out.append(defect("silueta_cambiada", f"Masa {mass:.2f}× la del maestro, rango {tol['masa_vs_maestro']}"))
    for name, spec in tol["anclas"].items():
        if not isinstance(spec, dict):
            continue
        if "rango_masa" in spec:
            r = view["anclas"][name] / max(1, m["anclas"][name])
            if not in_range(r, spec["rango_masa"]):
                out.append(defect("accesorio_alterado", f"{name}: {r:.2f}× el maestro, rango {spec['rango_masa']}"))
        elif "px" in spec and not in_range(view["ojo_px"], spec["px"]):
            out.append(defect("accesorio_alterado", f"ojo: {view['ojo_px']} px, rango {spec['px']}"))
    if view["manometro"] is None:
        out.append(defect("accesorio_alterado", "manometro: no se encuentra"))
    else:
        r = view["manometro"]["ancho"] / m["manometro"]["ancho"]
        if not in_range(r, tol["escala_corporal_manometro"]["rango"]):
            out.append(defect("escala_corporal", f"Manómetro {r:.2f}× el del maestro"))
    if view["ojo_x"] is not None and view["ojo_x"] >= view["centro_masa_x"]:
        out.append(defect("orientacion", "El ojo queda a la derecha del centro de masa: no mira a la izquierda"))
    if len(view["pies"]) != 2:
        out.append(defect("pies_ilegibles", f"Se leen {len(view['pies'])} apoyos en la base", "aviso"))
    return out


def stage_c(png_bytes, pose_type, actor, declared_step=False):
    """Etapa C: el resultado, contra maestro, DIR-02 y tolerancias. No usa el original ni B."""
    tol = tolerances()
    cell = tol["celda"]
    rgba = decode_png(png_bytes)
    v = measure(rgba, actor)
    m = master_measure(actor)
    d = []
    if v["dimensiones"] != [cell["ancho"], cell["alto"]]:
        return {"medidas": v, "defectos": [defect("dimensiones", f"{v['dimensiones']} en lugar de {cell['ancho']}×{cell['alto']}")]}
    if v.get("vacio"):
        return {"medidas": v, "defectos": [defect("silueta_vacia", "Fotograma vacío")]}
    if v["alfa"] != tol["alfa"]["valores"]:
        d.append(defect("transparencia", f"Alfa {v['alfa']}; solo se admite {tol['alfa']['valores']}"))
    if len(v["fuera_de_paleta"]) > tol["paleta"]["fuera_de_paleta_max"]:
        d.append(defect("color_no_autorizado", f"{len(v['fuera_de_paleta'])} tintes fuera de los 12: {sorted(v['fuera_de_paleta'])[:6]}"))
    if v["tintes_usados"] < tol["paleta"]["tintes_usados_min"]:
        d.append(defect("paleta_pobre", f"{v['tintes_usados']} de 12 tintes, mínimo {tol['paleta']['tintes_usados_min']}"))
    if v["fila_base"] != cell["fila_base"]:
        d.append(defect("pivote", f"Apoyo en la fila {v['fila_base']}, el pivote ({cell['pivote'][0]},{cell['pivote'][1]}) exige la fila {cell['fila_base']}"))
    ratio = v["alto"] / m["alto"]
    bounds = tol["altura_vs_maestro"][pose_type]
    if ratio < bounds[0]:
        d.append(defect("personaje_pequeno", f"Alto {ratio:.2f}× el maestro, mínimo {bounds[0]}"))
    elif ratio > bounds[1]:
        d.append(defect("personaje_grande", f"Alto {ratio:.2f}× el maestro, máximo {bounds[1]}"))
    dir02 = dir02_measure()
    r2 = v["alto"] / dir02["alto"]
    if not in_range(r2, tol["altura_vs_dir02"]["rango"]):
        d.append(defect("altura_dir02", f"Alto {r2:.2f}× el sprite de combate DIR-02, rango {tol['altura_vs_dir02']['rango']}"))
    d += anatomy(v, m, pose_type, stage="C")
    pies = tol["pies"]
    if len(v["pies"]) >= 1 and len(m["pies"]) == 2:
        rear = abs(v["pies"][-1] - m["pies"][-1])
        if rear > pies["pie_trasero_desplazamiento_max_px"]:
            d.append(defect("pies_desplazados", f"Pie trasero a {rear:.1f} px del maestro, máximo {pies['pie_trasero_desplazamiento_max_px']}"))
        if len(v["pies"]) == 2:
            front = abs(v["pies"][0] - m["pies"][0])
            limit = pies["pie_delantero_paso_declarado_max_px"] if declared_step else pies["pie_delantero_desplazamiento_max_px"]
            if front > limit:
                d.append(defect("pies_desplazados", f"Pie delantero a {front:.1f} px del maestro, máximo {limit}"))
    if pose_type == "reposo":
        j = iou(rgba, load_rgba(metrics()[actor]["ruta"]))
        if j < tol["silueta_iou_reposo_min"]:
            d.append(defect("silueta_cambiada", f"IoU {j:.2f} con el reposo aprobado"))
    v["altura_vs_maestro"] = round(ratio, 3)
    v["altura_vs_dir02"] = round(r2, 3)
    return {"medidas": v, "defectos": d}


_DIR02 = {}


def dir02_measure():
    """Sprite de combate DIR-02 (0d93324), copiado y verificado por hash en docs/art-bridge-02/referencias."""
    if not _DIR02:
        import hashlib
        from .imaging import ROOT
        ref = tolerances()["referencia_dir02"]
        raw = (ROOT / "docs/art-bridge-02/referencias/dir02_estudio-confinado.png").read_bytes()
        if hashlib.sha256(raw).hexdigest() != ref["sha256"]:
            raise ArtError("La referencia DIR-02 no coincide con la registrada")
        rgba = decode_png(raw)
        ys, xs = np.nonzero(rgba[..., 3] > 0)
        _DIR02.update(alto=int(ys.max() - ys.min() + 1), ancho=int(xs.max() - xs.min() + 1), rgba=rgba)
    return _DIR02


def blocking(report):
    return [x for x in report["defectos"] if x["severidad"] == "bloqueante"]
