"""Piloto ART-BRIDGE-02: El Confinado, preparación y ataque de contacto, con los originales reales.

Pasa cada original por el puente (A, B y C) con una base SQLite temporal fuera del repositorio y
guarda en docs/art-bridge-02/piloto la evidencia: recortes sin modificar, resultados, comparativas,
vista previa animada e informe. No genera imágenes nuevas ni consume proveedores.
"""
import base64
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

from artbridge import config as cfg  # noqa: E402
from artbridge.imaging import ROOT, background_mask, decode_png, metrics, nearest_labels, palette  # noqa: E402
from artbridge.service import Bridge  # noqa: E402
from artbridge.store import sha  # noqa: E402
from artbridge.validate import crop as crop_fn, labels_to_rgba, pool  # noqa: E402

OUT = ROOT / "docs/art-bridge-02/piloto"
ACTOR = "confinado_maestro"
SHEET = "docs/art-bridge-01/piloto/original.png"
BOXES = {"reposo": [120, 137, 555, 585], "preparacion": [840, 162, 1280, 585], "contacto": [1452, 152, 2063, 585]}
CANDIDATES = [
    ("confinado_preparacion_01", "ab01_preparacion", SHEET, BOXES["preparacion"], {"box": BOXES["reposo"]}, False),
    ("confinado_ataque_contacto_01", "ab01_contacto", SHEET, BOXES["contacto"], {"box": BOXES["reposo"]}, True),
    ("confinado_ataque_contacto_01", "artrev02_test1b", "docs/art-rev-02/pruebas-fase1/test_1b_confinado_edicion_ataque_raw.jpg", None, "manometro", True),
]
PROMPT = ("Pilot ART-BRIDGE-02 over existing originals: ImageGen sheet of ART-BRIDGE-01 and ART-REV-02 test 1b. "
          "No new generation; manual provider replay.")
BG = "#28302e"


def x4(rgba, size=(224, 264)):
    return Image.fromarray(rgba, "RGBA").resize(size, Image.Resampling.NEAREST)


def diagnostic(raw, box, scale):
    """Solo para revisión: la figura a escala común sin recortar a la celda. No es un entregable."""
    rgba = crop_fn(decode_png(raw), box)
    fg = ~background_mask(rgba)
    labels, _ = nearest_labels(rgba, palette(ACTOR))
    native = pool(labels, fg, scale)
    ys, xs = np.nonzero(native >= 0)
    return labels_to_rgba(native[ys.min():ys.max() + 1, xs.min():xs.max() + 1], palette(ACTOR))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    master = decode_png((ROOT / metrics()[ACTOR]["ruta"]).read_bytes())
    dir02 = decode_png((ROOT / "docs/art-bridge-02/referencias/dir02_estudio-confinado.png").read_bytes())
    with tempfile.TemporaryDirectory() as tmp:
        bridge = Bridge(cfg.load({"ART_BRIDGE_DB": str(Path(tmp) / "piloto.sqlite")}))
        job = bridge.prepare_generation(ACTOR, "imagegen-manual", PROMPT, idempotency_key="art-bridge-02-piloto")
        bridge.submit_generation(job)
        report = {"job": job, "maestro_sha256": metrics()[ACTOR]["sha256"],
                  "tolerancias_sha256": sha((ROOT / "docs/art-bridge-02/tolerancias.json").read_bytes()),
                  "aprobacion": "pending_mateo", "candidatos": []}
        rows = []
        for pose, label, path, box, ref, step in CANDIDATES:
            raw = (ROOT / path).read_bytes()
            src = f"{path} sha256:{sha(raw)} recorte:{box}"
            r = bridge.import_generated_image(job, pose, base64.b64encode(raw).decode(), src, crop=box,
                                              scale_reference=ref, declared_step=step)
            original = crop_fn(decode_png(raw), box)
            result = None
            if r["sprite_sha256"]:
                with bridge.store.connect() as db:
                    data = bridge.store.blob(db, r["sprite_sha256"])
                (OUT / f"resultado_{label}.png").write_bytes(data)
                result = decode_png(data)
            scale = r["procesamiento"].get("escala_entera") or bridge._scale(raw, box, ref, ACTOR)[0]
            diag = diagnostic(raw, box, scale)
            Image.fromarray(diag, "RGBA").save(OUT / f"diagnostico_escala_comun_{label}.png")
            report["candidatos"].append({"etiqueta": label, **r, "original": path, "recorte": box, "escala_entera": scale})
            rows.append((label, pose, r["veredicto"], original, result, diag, r))
        report["estado_trabajo"] = bridge.get_generation_status(job)
        report["auditoria"] = bridge.get_audit_log()["cadena"]
    (OUT / "informe.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    comparison(rows, master, dir02)
    preview(rows, master)
    print(json.dumps([(c["etiqueta"], c["veredicto"], [d["codigo"] for d in c["defectos_a"] + c["defectos_c"]]) for c in report["candidatos"]], ensure_ascii=False))


def comparison(rows, master, dir02):
    """Maestro | DIR-02 | original | escala común (sin recorte) | resultado en celda | superposición con el maestro."""
    cols = ["Maestro aprobado", "DIR-02 (0d93324)", "Original sin modificar", "Escala común, sin recortar", "Resultado 56x66", "Sobre el maestro"]
    cw, ch = 330, 300
    sheet = Image.new("RGB", (cw * len(cols), (ch + 60) * len(rows) + 30), BG)
    d = ImageDraw.Draw(sheet)
    for i, c in enumerate(cols):
        d.text((cw * i + 8, 8), c, fill="white")
    for j, (label, pose, verdict, original, result, diag, r) in enumerate(rows):
        y = 30 + j * (ch + 60)
        tiles = [x4(master), x4(dir02)]
        o = Image.fromarray(original, "RGBA")
        o.thumbnail((cw - 20, ch - 20))
        tiles.append(o)
        dg = Image.fromarray(diag, "RGBA")
        tiles.append(dg.resize((dg.width * 4, dg.height * 4), Image.Resampling.NEAREST))
        if result is not None:
            tiles.append(x4(result))
            onion = master.copy()
            onion[..., 3] = (onion[..., 3] * 0.35).astype(np.uint8)
            over = Image.alpha_composite(Image.fromarray(onion, "RGBA"), Image.fromarray(result, "RGBA"))
            tiles.append(over.resize((224, 264), Image.Resampling.NEAREST))
        for i, t in enumerate(tiles):
            frame = Image.new("RGBA", (cw - 10, ch), BG)
            t.thumbnail((cw - 10, ch)) if t.width > cw - 10 else None
            frame.paste(t, ((cw - 10 - t.width) // 2, ch - t.height), t)
            sheet.paste(frame, (cw * i, y), frame)
        if result is None:
            d.text((cw * 4 + 8, y + ch // 2), ("Sin resultado: " + (r["procesamiento"].get("error") or "rechazado en A")).replace("×", "x")[:60], fill="#ff9a8a")
        codes = ", ".join(sorted({x["codigo"] for x in r["defectos_a"] + r["defectos_c"] if x["severidad"] == "bloqueante"})) or "ninguno"
        d.text((8, y + ch + 8), f"{label} -> {pose}  ·  veredicto: {verdict}  ·  bloqueantes: {codes}", fill="white")
        d.line([(0, y + ch + 50), (sheet.width, y + ch + 50)], fill="#46504d")
    sheet.save(OUT / "comparativa.png")


def preview(rows, master):
    """Vista previa animada a x4: reposo aprobado y cada candidato procesado (rotulado si fue rechazado)."""
    frames = [("reposo aprobado", master)]
    for label, pose, verdict, _, result, diag, _ in rows:
        img = result if result is not None else None
        if img is None:
            cell = np.zeros((66, 56, 4), dtype=np.uint8)
            h, w = diag.shape[:2]
            x0 = max(0, 56 - w)
            cell[66 - min(h, 66):, x0:x0 + min(w, 56)] = diag[-min(h, 66):, :min(w, 56)]
            img = cell
        frames.append((f"{label}: {verdict}", img))
    out = []
    for text, img in frames:
        canvas = Image.new("RGBA", (300, 300), BG)
        tile = x4(img)
        canvas.paste(tile, (38, 10), tile)
        ImageDraw.Draw(canvas).text((6, 282), text[:46], fill="white")
        out.append(canvas.convert("P", palette=Image.Palette.ADAPTIVE))
    out[0].save(OUT / "vista_previa.gif", save_all=True, append_images=out[1:], duration=[700] + [500] * (len(out) - 1), loop=0)


if __name__ == "__main__":
    main()
