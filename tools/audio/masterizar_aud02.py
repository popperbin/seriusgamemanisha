"""Masterización a OGG Vorbis para Godot y auditoría QA completa de AUD-02.

Convierte los 37 maestros WAV de `assets/audio/aud_02/maestros/` a `assets/audio/aud_02/ogg/`
usando FFmpeg (44.1 kHz, Vorbis), actualiza las banderas `loop` en `.ogg.import`,
valida picos/RMS/bucles y genera `docs/audio/AUD-02-procedencia.md`.
"""

from __future__ import annotations

import json
import os
import sys

from masterizar_fase1 import analyze_wav, inspect_ogg, run_ffmpeg_to_ogg


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AUD2_DIR = os.path.join(ROOT_DIR, "assets", "audio", "aud_02")
CATALOG_PATH = os.path.join(AUD2_DIR, "catalogo_fase2.json")
OGG_DIR = os.path.join(AUD2_DIR, "ogg")
PROC_PATH = os.path.join(ROOT_DIR, "docs", "audio", "AUD-02-procedencia.md")


def actualizar_imports_y_procedencia(catalog: list[dict]) -> None:
    """Sincroniza `loop=` en `.ogg.import` y escribe `AUD-02-procedencia.md`."""
    lines = [
        "# AUD-02 · Registro de procedencia, métricas QA y licencias",
        "",
        "> Todos los activos de AUD-02 en `assets/audio/aud_02/` son **creaciones originales del proyecto MATNICHAN**. Se conservan intactos los 14 maestros WAV y 14 OGG de AUD-01 en `assets/audio/aud_01/`.",
        "",
        "| ID | OGG (`assets/audio/aud_02/ogg/`) | Bus | Canales | Duración | Bucle | Pico WAV | RMS WAV | Salto costura | Bytes OGG | Licencia |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for e in catalog:
        imp_path = os.path.join(ROOT_DIR, e["ogg_godot"].replace("/", os.sep) + ".import")
        if os.path.exists(imp_path):
            with open(imp_path, "r", encoding="utf-8") as fh:
                txt = fh.read()
            want = "loop=true" if e["bucle"] else "loop=false"
            txt = txt.replace("loop=false", want).replace("loop=true", want)
            with open(imp_path, "w", encoding="utf-8") as fh:
                fh.write(txt)
        w = e["qa_wav"]
        o = e["qa_ogg"]
        ch = "Mono" if e["canales"] == 1 else "Estéreo"
        lp = "Sí" if e["bucle"] else "No"
        sm = f"{w['loop_seam_jump_dbfs']} dBFS" if w["loop_seam_jump_dbfs"] is not None else "—"
        lines.append(
            f"| `{e['id']}` | `{e['id']}.ogg` | `{e['bus']}` | {ch} | {e['duracion_s']:.2f} s | "
            f"{lp} | {w['peak_dbfs']} dBFS | {w['rms_dbfs']} dBFS | {sm} | {o['bytes']} B | Original AUD-02 |"
        )
    lines.extend(["", "Total AUD-02: **37 maestros WAV + 37 OGG Vorbis 44.1 kHz** (51 recursos totales sumando AUD-01)."])
    with open(PROC_PATH, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"[OK] Imports actualizados y procedencia escrita en {PROC_PATH}", flush=True)


def main() -> None:
    os.makedirs(OGG_DIR, exist_ok=True)
    with open(CATALOG_PATH, "r", encoding="utf-8") as fh:
        catalog = json.load(fh)

    if "--solo-docs" not in sys.argv:
        for entry in catalog:
            wav_path = os.path.join(ROOT_DIR, entry["wav_maestro"].replace("/", os.sep))
            ogg_path = os.path.join(ROOT_DIR, entry["ogg_godot"].replace("/", os.sep))
            wav_qa = analyze_wav(wav_path, entry["bucle"])
            run_ffmpeg_to_ogg(wav_path, ogg_path, entry["canales"], entry["bucle"], wav_qa["duration_wav_s"])
            ogg_qa = inspect_ogg(ogg_path)
            entry["qa_wav"] = wav_qa
            entry["qa_ogg"] = ogg_qa
            entry["godot_import_loop"] = entry["bucle"]
            seam_txt = (
                f", salto_bucle={wav_qa['loop_seam_jump_dbfs']} dBFS"
                if wav_qa["loop_seam_jump_dbfs"] is not None
                else ""
            )
            print(
                f"[QA] {entry['id']}: WAV {wav_qa['peak_dbfs']} dBFS / RMS {wav_qa['rms_dbfs']} dBFS{seam_txt} | "
                f"OGG {ogg_qa['duration_ogg_s']}s, {ogg_qa['bytes']} B, max {ogg_qa['ogg_max_db']} dB",
                flush=True,
            )

        with open(CATALOG_PATH, "w", encoding="utf-8") as fh:
            json.dump(catalog, fh, ensure_ascii=False, indent=2)
        print(f"[OK] Catálogo AUD-02 actualizado con QA en {CATALOG_PATH}", flush=True)

    actualizar_imports_y_procedencia(catalog)


if __name__ == "__main__":
    main()
