"""Masterización a OGG Vorbis para Godot y auditoría técnica de Fase 1 (AUD-01).

Convierte los maestros WAV de `assets/audio/aud_01/maestros/` a `assets/audio/aud_01/ogg/`
usando FFmpeg (44.1 kHz, Vorbis), comprueba niveles de pico/RMS, ausencia de recorte,
continuidad de bucle y compatibilidad Godot Windows/Web.
"""

from __future__ import annotations

import array
import json
import math
import os
import re
import subprocess
import wave


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AUD_DIR = os.path.join(ROOT_DIR, "assets", "audio", "aud_01")
CATALOG_PATH = os.path.join(AUD_DIR, "catalogo_fase1.json")
OGG_DIR = os.path.join(AUD_DIR, "ogg")


def analyze_wav(wav_path: str, is_loop: bool) -> dict:
    """Mide pico, RMS, offset DC y salto de costura en bucles directamente sobre el PCM."""
    with wave.open(wav_path, "rb") as wf:
        ch = wf.getnchannels()
        sr = wf.getframerate()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    samples = array.array("h")
    samples.frombytes(raw)
    total = len(samples)
    peak = 0
    sum_sq = 0.0
    sum_val = 0
    for s in samples:
        a = abs(s)
        if a > peak:
            peak = a
        sum_sq += s * s
        sum_val += s

    peak_db = 20.0 * math.log10(peak / 32767.0) if peak > 0 else -120.0
    rms_db = 20.0 * math.log10(math.sqrt(sum_sq / max(1, total)) / 32767.0) if sum_sq > 0 else -120.0
    dc_offset = (sum_val / max(1, total)) / 32767.0

    seam_jump_db = None
    if is_loop and nframes > 2:
        # Compara la última muestra de cada canal con la primera muestra
        max_jump = 0
        for c in range(ch):
            first = samples[c]
            last = samples[(nframes - 1) * ch + c]
            jump = abs(first - last)
            if jump > max_jump:
                max_jump = jump
        seam_jump_db = 20.0 * math.log10(max_jump / 32767.0) if max_jump > 0 else -120.0

    return {
        "sample_rate_hz": sr,
        "channels": ch,
        "frames": nframes,
        "duration_wav_s": round(nframes / sr, 4),
        "peak_dbfs": round(peak_db, 2),
        "rms_dbfs": round(rms_db, 2),
        "dc_offset": round(dc_offset, 6),
        "loop_seam_jump_dbfs": round(seam_jump_db, 2) if seam_jump_db is not None else None,
        "clipping": peak >= 32767,
    }


def run_ffmpeg_to_ogg(wav_path: str, ogg_path: str, channels: int, is_loop: bool, dur_s: float) -> None:
    """Exporta WAV maestro a OGG Vorbis 44.1 kHz compatible con Godot 4.7 (Windows/Web)."""
    q = "5" if channels == 1 else "6"
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        wav_path,
        "-ar",
        "44100",
        "-ac",
        str(channels),
    ]
    if not is_loop and dur_s <= 1.5:
        fade_out_st = max(0.05, dur_s - 0.03)
        cmd.extend(["-af", f"afade=t=in:st=0:d=0.001,afade=t=out:st={fade_out_st:.3f}:d=0.025"])
    cmd.extend(["-c:a", "libvorbis", "-q:a", q, ogg_path])
    subprocess.run(cmd, check=True)


def inspect_ogg(ogg_path: str) -> dict:
    """Verifica con ffprobe y volumedetect la integridad del archivo OGG final."""
    probe = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "stream=codec_name,sample_rate,channels,duration:format=size",
            "-of",
            "json",
            ogg_path,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    info = json.loads(probe.stdout)
    stream = info["streams"][0]

    vol = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", ogg_path, "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    max_v = None
    mean_v = None
    m1 = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vol.stderr)
    m2 = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vol.stderr)
    if m1:
        max_v = float(m1.group(1))
    if m2:
        mean_v = float(m2.group(1))

    return {
        "codec": stream.get("codec_name"),
        "sample_rate_hz": int(stream.get("sample_rate", 0)),
        "channels": int(stream.get("channels", 0)),
        "duration_ogg_s": round(float(stream.get("duration", 0.0)), 4),
        "bytes": int(info["format"].get("size", 0)),
        "ogg_max_db": max_v,
        "ogg_mean_db": mean_v,
    }


def main() -> None:
    os.makedirs(OGG_DIR, exist_ok=True)
    with open(CATALOG_PATH, "r", encoding="utf-8") as fh:
        catalog = json.load(fh)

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
            f"OGG {ogg_qa['duration_ogg_s']}s, {ogg_qa['bytes']} B, max {ogg_qa['ogg_max_db']} dB"
        )

    with open(CATALOG_PATH, "w", encoding="utf-8") as fh:
        json.dump(catalog, fh, ensure_ascii=False, indent=2)
    print(f"[OK] Catálogo actualizado con auditoría QA en {CATALOG_PATH}")


if __name__ == "__main__":
    main()
