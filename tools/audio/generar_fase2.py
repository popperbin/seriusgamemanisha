"""Generador reproducible de música contextual, ambientes y SFX sincronizados (AUD-02).

Produce 37 maestros WAV PCM (44.1 kHz, 16-bit) en `assets/audio/aud_02/maestros/`
sin tocar ni sobrescribir los 14 recursos originales de AUD-01 (`assets/audio/aud_01/`).
"""

from __future__ import annotations

import json
import math
import os
import random

from matnichan_dsp import (
    SR,
    TWO_PI,
    StereoBuffer,
    note_hz,
    synth_analog_lead,
    synth_analog_pad,
    synth_brass_ring_drop,
    synth_felt_piano,
    synth_footstep,
    synth_industrial_hit,
    synth_paper_rustle,
    synth_plucked_string,
    synth_radio_static,
    synth_relay_tick,
    synth_sia_chime,
    synth_tube_bass,
    synth_utopia_organ,
    synth_warm_strings,
    synth_water_drip,
    synth_wind_texture,
    synth_woodwind,
)


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MASTERS_DIR = os.path.join(ROOT_DIR, "assets", "audio", "aud_02", "maestros")
CATALOG_PATH = os.path.join(ROOT_DIR, "assets", "audio", "aud_02", "catalogo_fase2.json")


def _add_chord(buf: StereoBuffer, start: float, notes: list[str], dur: float, synth_fn, spread: float = 0.4, **kwargs) -> None:
    denom = max(1, len(notes) - 1)
    for idx, n in enumerate(notes):
        pan = -spread + (2.0 * spread * idx / denom) if len(notes) > 1 else 0.0
        buf.add_mono(start, synth_fn(note_hz(n), dur, **kwargs), pan=pan)


# ==============================================================================
# A. MÚSICA CONTEXTUAL Y VARIACIONES DEL MOTIVO «ÚLTIMA SEÑAL»
# ==============================================================================

def build_mus_exterior_exploracion() -> tuple[StereoBuffer, dict]:
    """Exterior: variación respirable C+A del motivo en laderas húmedas (75 BPM, 10 compases = 32.0 s)."""
    loop_sec = 32.0
    beat = 0.8  # 75 BPM -> 3.2 s/compás
    buf = StereoBuffer(loop_sec + 3.5)

    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=330.0, mod_hz=0.0625, amp=0.14, seed=1001), pan=-0.5)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=410.0, mod_hz=0.09375, amp=0.12, seed=1002), pan=0.5)

    chords = [
        ("D3", ["D4", "A4", "E5"]),
        ("Bb2", ["D4", "F4", "Bb4"]),
        ("G2", ["D4", "G4", "Bb4"]),
        ("D3", ["D4", "F4", "A4"]),
        ("C3", ["C4", "G4", "D5"]),
        ("Bb2", ["D4", "F4", "A4"]),
        ("G2", ["D4", "G4", "Bb4"]),
        ("A2", ["C#4", "E4", "A4"]),
        ("D3", ["D4", "F4", "A4"]),
        ("A2", ["D4", "E4", "A4"]),
    ]
    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        _add_chord(buf, t0, triad[:2], 3.7 * beat, synth_warm_strings, spread=0.45, vel=0.25, attack=0.7, release=0.9)
        buf.add_mono(t0, synth_felt_piano(note_hz(bass), 2.5 * beat, vel=0.42, seed=bar), pan=-0.12)
        for step, n in enumerate([triad[0], triad[1], triad[2], triad[1]]):
            buf.add_mono(
                t0 + step * beat,
                synth_plucked_string(note_hz(n), 1.35 * beat, vel=0.38 if step % 2 == 0 else 0.28, brightness=0.36, seed=bar * 4 + step),
                pan=-0.28 + 0.18 * step,
            )

    # Frases espaciadas del motivo en viento madera y piano
    phrases = [
        (1.0, "A4", 1.5, "ww"), (2.5, "Bb4", 1.0, "ww"), (3.5, "A4", 2.0, "ww"),
        (8.0, "F4", 1.5, "pf"), (9.5, "E4", 1.5, "pf"), (11.0, "D4", 3.0, "pf"),
        (17.0, "D4", 1.0, "ww"), (18.0, "F4", 1.0, "ww"), (19.0, "G4", 1.0, "ww"), (20.0, "A4", 2.5, "ww"),
        (25.0, "Bb4", 1.5, "pf"), (26.5, "A4", 1.0, "pf"), (27.5, "F4", 1.5, "pf"), (29.0, "E4", 2.5, "pf"),
    ]
    for b_pos, note, b_dur, inst in phrases:
        t = b_pos * beat
        if inst == "ww":
            buf.add_mono(t, synth_woodwind(note_hz(note), b_dur * beat, vel=0.50), pan=0.12)
        else:
            buf.add_mono(t, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.52, seed=int(b_pos * 3)), pan=-0.14)

    for td in (5.2, 14.8, 22.4, 29.6):
        buf.add_mono(td, synth_water_drip(980.0 + td * 12.0, vel=0.18), pan=-0.42 if int(td) % 2 else 0.42)

    buf.apply_reverb(mix=0.34, decay=0.62, damping=0.38)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.15, hiss_level=0.0010, seed=1003)
    out.normalize_peak(-2.2)
    return out, {
        "id": "aud02_mus_exterior_exploracion",
        "categoria": "musica_contextual",
        "titulo": "Exterior · Exploración de laderas (bucle 32 s)",
        "escena": "exterior",
        "bus": "Musica",
        "bpm": 75,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Viento húmedo, gotas, cuerda pulsada, madera y piano con variación espaciada de Última Señal",
    }


def build_mus_ingeniero_motivo() -> tuple[StereoBuffer, dict]:
    """Motivo del Ingeniero: variación íntima de taller (80 BPM, 8 compases = 24.0 s)."""
    loop_sec = 24.0
    beat = 0.75
    buf = StereoBuffer(loop_sec + 3.0)
    chords = [
        ("D3", ["D4", "F4", "A4"]),
        ("G2", ["D4", "G4", "Bb4"]),
        ("Bb2", ["D4", "F4", "A4"]),
        ("A2", ["C#4", "E4", "A4"]),
        ("D3", ["D4", "F4", "A4"]),
        ("F3", ["C4", "F4", "A4"]),
        ("G2", ["D4", "G4", "Bb4"]),
        ("A2", ["D4", "E4", "A4"]),
    ]
    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        _add_chord(buf, t0, triad, 3.6 * beat, synth_warm_strings, spread=0.36, vel=0.26, attack=0.5, release=0.7)
        buf.add_mono(t0, synth_felt_piano(note_hz(bass), 2.0 * beat, vel=0.52, seed=bar + 5), pan=-0.10)
        for step in range(8):
            n = triad[step % 3] if step != 0 else bass
            buf.add_mono(
                t0 + step * 0.5 * beat,
                synth_plucked_string(note_hz(n), 0.9 * beat, vel=0.45 if step % 2 == 0 else 0.32, brightness=0.36, seed=bar * 10 + step),
                pan=-0.22 + 0.08 * (step % 4),
            )
        # Reloj de taller en negras suaves
        for q in (1, 3):
            buf.add_mono(t0 + q * beat, synth_relay_tick(vel=0.14, bright=1400.0, seed=bar * 4 + q), pan=0.30)

    melody = [
        (0.0, "D4", 1.5), (1.5, "A4", 1.5), (3.0, "F4", 1.0),
        (4.0, "G4", 2.0), (6.0, "F4", 1.0), (7.0, "E4", 1.0),
        (8.0, "D4", 2.5), (10.5, "F4", 1.5),
        (12.0, "E4", 3.2),
        (16.0, "D4", 1.0), (17.0, "F4", 1.0), (18.0, "A4", 2.0),
        (20.0, "C5", 2.0), (22.0, "A4", 2.0),
        (24.0, "Bb4", 1.5), (25.5, "A4", 1.0), (26.5, "G4", 1.5),
        (28.0, "E4", 3.2),
    ]
    for b_pos, note, b_dur in melody:
        buf.add_mono(b_pos * beat, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.66, seed=int(b_pos * 6)), pan=-0.06)

    buf.apply_reverb(mix=0.28, decay=0.52, damping=0.44)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.18, hiss_level=0.0009, seed=1010)
    out.normalize_peak(-2.0)
    return out, {
        "id": "aud02_mus_ingeniero_motivo",
        "categoria": "musica_contextual",
        "titulo": "Motivo del Ingeniero · Taller íntimo (bucle 24 s)",
        "escena": "mochila_personajes",
        "bus": "Musica",
        "bpm": 80,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Piano de fieltro, cuerda pulsada Karplus-Strong, cuerdas suaves y tictac de banco",
    }


def build_mus_almacen_pulso() -> tuple[StereoBuffer, dict]:
    """Almacén (ámbar): ostinato de inventario discreto para parejas (80 BPM, 8 compases = 24.0 s)."""
    loop_sec = 24.0
    beat = 0.75
    buf = StereoBuffer(loop_sec + 2.5)
    chords = [
        ("D3", ["D4", "F4", "A4"]),
        ("D3", ["D4", "G4", "A4"]),
        ("Bb2", ["D4", "F4", "Bb4"]),
        ("C3", ["C4", "E4", "G4"]),
        ("D3", ["D4", "F4", "A4"]),
        ("F3", ["C4", "F4", "A4"]),
        ("G2", ["D4", "G4", "Bb4"]),
        ("A2", ["C#4", "E4", "A4"]),
    ]
    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        _add_chord(buf, t0, triad, 3.6 * beat, synth_analog_pad, spread=0.38, vel=0.28, cutoff=720.0, wow=0.0020)
        buf.add_mono(t0, synth_tube_bass(note_hz(bass), 1.5 * beat, vel=0.45), pan=0.0)
        buf.add_mono(t0 + 2.0 * beat, synth_tube_bass(note_hz(bass), 1.4 * beat, vel=0.38), pan=0.0)
        for step in range(8):
            note = triad[step % 3]
            buf.add_mono(
                t0 + step * 0.5 * beat,
                synth_plucked_string(note_hz(note), 0.72 * beat, vel=0.40 if step % 2 == 0 else 0.28, brightness=0.32, seed=bar * 9 + step),
                pan=-0.20 + 0.08 * (step % 4),
            )
        if bar % 2 == 1:
            buf.add_mono(t0 + 1.5 * beat, synth_felt_piano(note_hz(triad[2]), 1.8 * beat, vel=0.42, seed=bar), pan=0.18)

    # Cita breve del motivo en los compases 4-5 sin estorbar la lectura de cartas
    for b_pos, note, b_dur in [(16.0, "A4", 1.5), (17.5, "F4", 1.0), (18.5, "E4", 1.5), (20.0, "D4", 2.5)]:
        buf.add_mono(b_pos * beat, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.48, seed=77), pan=-0.10)

    buf.apply_reverb(mix=0.24, decay=0.48, damping=0.50)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.25, hiss_level=0.0012, seed=1020)
    out.normalize_peak(-2.2)
    return out, {
        "id": "aud02_mus_almacen_pulso",
        "categoria": "musica_contextual",
        "titulo": "Almacén · Pulso de abastecimiento ámbar (bucle 24 s)",
        "escena": "almacen",
        "bus": "Musica",
        "bpm": 80,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Cuerda pulsada amortiguada, bajo de válvula cálido y pad de cinta en umbral bajo",
    }


def build_mus_laboratorio_pulso() -> tuple[StereoBuffer, dict]:
    """Laboratorio (verde): armonía suspendida de osciloscopio y rompecabezas (88 BPM, 8 compases = 21.818 s)."""
    beat = 60.0 / 88.0
    loop_sec = round(8 * 4.0 * beat, 4)  # 21.8182 s exactos
    buf = StereoBuffer(loop_sec + 2.5)
    chords = [
        ("D3", ["E4", "A4", "D5"]),
        ("C3", ["E4", "G4", "D5"]),
        ("Bb2", ["D4", "F4", "C5"]),
        ("A2", ["E4", "A4", "B4"]),
        ("D3", ["F4", "A4", "E5"]),
        ("G2", ["D4", "G4", "B4"]),
        ("Bb2", ["D4", "F4", "A4"]),
        ("A2", ["E4", "G4", "A4"]),
    ]
    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        _add_chord(buf, t0, triad, 3.6 * beat, synth_analog_pad, spread=0.42, vel=0.34, cutoff=1100.0, wow=0.0022)
        buf.add_mono(t0, synth_tube_bass(note_hz(bass), 3.6 * beat, vel=0.44), pan=0.0)
        # Pings suaves de circuito en semicorcheas alternas
        for step in range(8):
            if step in (0, 2, 3, 5, 6):
                n = triad[step % 3]
                buf.add_mono(t0 + step * 0.5 * beat, synth_sia_chime(note_hz(n), 0.30, vel=0.22), pan=-0.25 if step % 2 else 0.25)
            if step % 2 == 0:
                buf.add_mono(t0 + step * 0.5 * beat, synth_relay_tick(vel=0.18, bright=2100.0, seed=bar * 8 + step), pan=0.18)

    for b_pos, note, b_dur in [(4.0, "A4", 2.0), (6.0, "G4", 1.5), (8.0, "F4", 2.0), (20.0, "D4", 1.5), (21.5, "A4", 1.5), (23.0, "B4", 2.0)]:
        buf.add_mono(b_pos * beat, synth_analog_lead(note_hz(note), b_dur * beat, vel=0.40, cutoff=1350.0), pan=-0.12)

    buf.apply_reverb(mix=0.28, decay=0.52, damping=0.45)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.20, hiss_level=0.0012, seed=1030)
    out.normalize_peak(-2.1)
    return out, {
        "id": "aud02_mus_laboratorio_pulso",
        "categoria": "musica_contextual",
        "titulo": "Laboratorio · Osciloscopio y circuito verde (bucle 21,82 s)",
        "escena": "laboratorio",
        "bus": "Musica",
        "bpm": 88,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Polisinte en modo Dórico/suspendido, pings de terminal, relés finos y bajo estable",
    }


def build_mus_combate_confinado() -> tuple[StereoBuffer, dict]:
    """Combate por turnos / El Confinado: tensión rítmica sin rasgos humanos (100 BPM, 10 compases = 24.0 s)."""
    loop_sec = 24.0
    beat = 0.60  # 100 BPM -> 2.4 s/compás
    buf = StereoBuffer(loop_sec + 3.0)

    bass_seq = ["D2", "D2", "Eb2", "D2", "Ab1", "D2", "F2", "Eb2", "G2", "A1"]
    pads = [
        ["D3", "A3", "Eb4"], ["D3", "Ab3", "D4"], ["Eb3", "Bb3", "F4"], ["D3", "A3", "E4"], ["Ab2", "D3", "Ab3"],
        ["D3", "F3", "Bb3"], ["F3", "C4", "Ab4"], ["Eb3", "G3", "Bb3"], ["G3", "Bb3", "D4"], ["A2", "E3", "Bb3"],
    ]
    for bar, (bass, triad) in enumerate(zip(bass_seq, pads)):
        t0 = bar * 4.0 * beat
        _add_chord(buf, t0, triad, 3.6 * beat, synth_analog_pad, spread=0.45, vel=0.36, cutoff=880.0, wow=0.0026)
        # Bajo pulsante en corcheas tácticas
        for step in range(8):
            vel = 0.68 if step in (0, 3, 6) else 0.42
            buf.add_mono(t0 + step * 0.5 * beat, synth_tube_bass(note_hz(bass), 0.40 * beat, vel=vel), pan=0.0)
        # Percusión mecánica contenida para no tapar SFX de combate
        buf.add_mono(t0, synth_industrial_hit(66.0, metallic=0.40, vel=0.52, seed=bar), pan=-0.06)
        buf.add_mono(t0 + 2.0 * beat, synth_industrial_hit(82.0, metallic=0.55, vel=0.40, seed=bar + 20), pan=0.08)
        for sub in range(8):
            buf.add_mono(t0 + sub * 0.5 * beat, synth_relay_tick(vel=0.30 if sub % 2 == 0 else 0.16, bright=2000.0, seed=bar * 8 + sub), pan=0.22 if sub % 2 else -0.22)

    # Inversión tensa del motivo «Última Señal» (salto descendente de tritono/quinta disminuida)
    inv_motif = [
        (0.0, "D4", 1.0), (1.0, "Ab3", 1.5), (2.5, "G3", 1.5),
        (4.0, "Ab3", 1.5), (5.5, "Bb3", 1.0), (6.5, "D4", 1.5),
        (16.0, "D4", 1.0), (17.0, "F4", 1.0), (18.0, "Eb4", 1.5), (19.5, "D4", 1.5),
        (24.0, "Ab4", 1.5), (25.5, "G4", 1.0), (26.5, "Eb4", 1.5), (28.0, "D4", 3.0),
        (32.0, "F4", 1.5), (33.5, "Eb4", 1.5), (35.0, "D4", 1.0), (36.0, "C#4", 3.0),
    ]
    for b_pos, note, b_dur in inv_motif:
        t = b_pos * beat
        sig = synth_analog_lead(note_hz(note), b_dur * beat, vel=0.52, cutoff=1500.0)
        buf.add_mono(t, sig, pan=-0.12)
        buf.add_mono(t + 0.5 * beat, sig, pan=0.24, gain=0.20)

    buf.apply_reverb(mix=0.26, decay=0.52, damping=0.48)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.30, hiss_level=0.0018, seed=1040)
    out.normalize_peak(-1.8)
    return out, {
        "id": "aud02_mus_combate_confinado",
        "categoria": "musica_contextual",
        "titulo": "Contención · Combate por turnos y El Confinado (bucle 24 s)",
        "escena": "contencion_combate",
        "bus": "Musica",
        "bpm": 100,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Inversión del motivo principal en lead analógico, bajo de válvula y percusión mecánica sin voz",
    }


def build_mus_victoria_estacion() -> tuple[StereoBuffer, dict]:
    """Victoria: resolución cálida y contenida sin grandilocuencia (80 BPM, 14.0 s one-shot)."""
    dur = 14.0
    beat = 0.75
    buf = StereoBuffer(dur)
    # Dm -> Bb -> C -> D mayor (tercera de Picardía serena)
    prog = [
        (0.0, "D3", ["D4", "F4", "A4"], 3.8 * beat),
        (4.0 * beat, "Bb2", ["D4", "F4", "Bb4"], 3.8 * beat),
        (8.0 * beat, "C3", ["C4", "E4", "G4"], 3.8 * beat),
        (12.0 * beat, "D3", ["D4", "F#4", "A4", "E5"], 6.0 * beat),
    ]
    for t0, bass, triad, d in prog:
        _add_chord(buf, t0, triad, d, synth_warm_strings, spread=0.45, vel=0.42, attack=0.45, release=1.4)
        buf.add_mono(t0, synth_felt_piano(note_hz(bass), d, vel=0.58, seed=int(t0 * 10)), pan=-0.10)

    mel = [
        (0.0, "D4", 1.0), (1.0, "F4", 1.0), (2.0, "A4", 2.0),
        (4.0, "Bb4", 1.5), (5.5, "A4", 1.0), (6.5, "G4", 1.5),
        (8.0, "E4", 2.0), (10.0, "G4", 2.0),
        (12.0, "F#4", 4.5), (14.0, "A4", 3.5),
    ]
    for b_pos, note, b_dur in mel:
        t = b_pos * beat
        buf.add_mono(t, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.68, seed=int(b_pos * 5)), pan=0.08)
        if b_pos >= 8.0:
            buf.add_mono(t, synth_woodwind(note_hz(note), b_dur * beat, vel=0.46), pan=-0.12)

    fade_n = int(1.6 * SR)
    for i in range(fade_n):
        idx = buf.n - fade_n + i
        g = 1.0 - (i / fade_n)
        buf.left[idx] *= g
        buf.right[idx] *= g

    buf.apply_reverb(mix=0.34, decay=0.60, damping=0.38)
    buf.apply_tape_character(warmth=0.16, hiss_level=0.0008, seed=1050)
    buf.normalize_peak(-1.8)
    return buf, {
        "id": "aud02_mus_victoria_estacion",
        "categoria": "musica_contextual",
        "titulo": "Victoria · Estación restablecida (resolución 14 s)",
        "escena": "victoria",
        "bus": "Musica",
        "bpm": 80,
        "duracion_s": dur,
        "bucle": False,
        "canales": 2,
        "instrumentacion": "Piano de fieltro, madera y cuerdas cálidas resolviendo el motivo hacia Re mayor",
    }


def build_mus_derrota_expedicion() -> tuple[StereoBuffer, dict]:
    """Derrota: caída seca de cinta y portadora fría sin melodrama (8.0 s one-shot)."""
    dur = 8.0
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_sia_chime(note_hz("D4"), 1.6, vel=0.58, degraded=True, seed=1060), pan=-0.15)
    buf.add_mono(0.18, synth_sia_chime(note_hz("A3"), 2.0, vel=0.55, degraded=True, seed=1061), pan=0.15)
    _add_chord(buf, 0.3, ["D3", "F3", "A3"], 5.0, synth_analog_pad, spread=0.35, vel=0.38, cutoff=560.0, wow=0.0065)
    buf.add_mono(0.5, synth_felt_piano(note_hz("D3"), 4.2, vel=0.54, seed=1062), pan=0.0)
    buf.add_mono(2.2, synth_radio_static(5.6, amp=0.10, crackle=0.004, seed=1063), pan=0.0)

    fade_n = int(1.5 * SR)
    for i in range(fade_n):
        idx = buf.n - fade_n + i
        g = 1.0 - (i / fade_n)
        buf.left[idx] *= g
        buf.right[idx] *= g

    buf.apply_reverb(mix=0.28, decay=0.55, damping=0.50)
    buf.apply_tape_character(warmth=0.35, hiss_level=0.0018, seed=1064)
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_mus_derrota_expedicion",
        "categoria": "musica_contextual",
        "titulo": "Derrota · Fin de la expedición (8 s)",
        "escena": "derrota",
        "bus": "Musica",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 2,
        "instrumentacion": "Caída de cinta en Re menor, piano apagado y estática de portadora fría",
    }


def build_mus_epilogo_silencio() -> tuple[StereoBuffer, dict]:
    """Epílogo «Era una grabación»: detención de cinta y vacío antes de hablar (16.0 s)."""
    dur = 16.0
    buf = StereoBuffer(dur)
    # 0-4s: última repetición cansada de la firma SIA degradada
    buf.add_mono(0.4, synth_sia_chime(note_hz("F4"), 0.28, vel=0.55, degraded=True, seed=1), pan=0.0)
    buf.add_mono(0.66, synth_sia_chime(note_hz("A4"), 0.28, vel=0.52, degraded=True, seed=2), pan=0.0)
    buf.add_mono(0.92, synth_sia_chime(note_hz("C5"), 0.55, vel=0.50, degraded=True, seed=3), pan=0.0)
    buf.add_mono(2.4, synth_relay_tick(vel=0.55, bright=1100.0, seed=1070), pan=0.0)

    # 2.5-16s: portadora solitaria y viento tenue hasta casi silencio expectante
    st = synth_radio_static(13.5, amp=0.075, crackle=0.002, seed=1071)
    for i in range(len(st)):
        st[i] *= max(0.15, 1.0 - 0.80 * (i / len(st)))
    buf.add_mono(2.5, st, pan=0.0)
    buf.add_mono(3.5, synth_analog_pad(note_hz("D2"), 9.5, vel=0.20, cutoff=260.0, wow=0.0012), pan=0.0)
    buf.add_mono(7.0, synth_felt_piano(note_hz("D4"), 4.0, vel=0.34, seed=1072), pan=-0.10)
    buf.add_mono(10.5, synth_felt_piano(note_hz("A3"), 4.2, vel=0.28, seed=1073), pan=0.10)

    fade_n = int(1.5 * SR)
    for i in range(fade_n):
        idx = buf.n - fade_n + i
        g = 1.0 - (i / fade_n)
        buf.left[idx] *= g
        buf.right[idx] *= g

    buf.apply_reverb(mix=0.32, decay=0.60, damping=0.46)
    buf.apply_tape_character(warmth=0.24, hiss_level=0.0010, seed=1074)
    buf.normalize_peak(-2.5)
    return buf, {
        "id": "aud02_mus_epilogo_silencio",
        "categoria": "musica_contextual",
        "titulo": "Epílogo · «Era una grabación» (16 s)",
        "escena": "epilogo_silencio",
        "bus": "Musica",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 2,
        "instrumentacion": "Firma degradada que se apaga con clic de cinta, portadora vacía y dos notas solitarias",
    }


def build_mus_refugio07_respuesta() -> tuple[StereoBuffer, dict]:
    """Refugio 07: esperanza pequeña y humana sin certeza ni fanfarria (75 BPM, 28.8 s -> 28.0 s)."""
    # 75 BPM = 0.8 s/negra, 3.2 s/compás -> 8 compases = 25.6 s exactos (bucle limpio)
    loop_sec = 25.6
    beat = 0.8
    buf = StereoBuffer(loop_sec + 3.5)

    chords = [
        ("D3", ["D4", "F#4", "A4"]),
        ("G2", ["D4", "G4", "B4"]),
        ("Bb2", ["D4", "F4", "A4"]),
        ("C3", ["C4", "E4", "G4"]),
        ("D3", ["D4", "F#4", "A4"]),
        ("A2", ["E4", "A4", "C#5"]),
        ("G2", ["D4", "G4", "B4"]),
        ("A2", ["D4", "E4", "A4"]),
    ]
    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        _add_chord(buf, t0, triad, 3.7 * beat, synth_warm_strings, spread=0.48, vel=0.30, attack=0.6, release=0.8)
        buf.add_mono(t0, synth_felt_piano(note_hz(bass), 3.0 * beat, vel=0.46, seed=bar + 80), pan=-0.10)
        for step in range(4):
            buf.add_mono(
                t0 + step * beat,
                synth_plucked_string(note_hz(triad[step % 3]), 1.3 * beat, vel=0.38, brightness=0.44, seed=bar * 4 + step),
                pan=-0.22 + 0.14 * step,
            )

    # Pulso suave de onda corta 07.0 y motivo luminoso de respuesta
    mel = [
        (0.5, "D4", 1.5), (2.0, "A4", 2.0),
        (4.0, "B4", 2.0), (6.0, "A4", 2.0),
        (8.0, "F4", 2.0), (10.0, "G4", 2.0),
        (12.0, "E4", 3.5),
        (16.0, "D4", 1.0), (17.0, "F#4", 1.0), (18.0, "A4", 2.0),
        (20.0, "C#5", 2.0), (22.0, "A4", 2.0),
        (24.0, "B4", 2.0), (26.0, "A4", 2.0),
        (28.0, "A4", 3.2),
    ]
    for b_pos, note, b_dur in mel:
        t = b_pos * beat
        buf.add_mono(t, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.62, seed=int(b_pos * 4)), pan=-0.06)
        buf.add_mono(t, synth_woodwind(note_hz(note), b_dur * beat, vel=0.44), pan=0.14)

    buf.apply_reverb(mix=0.34, decay=0.60, damping=0.36)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.14, hiss_level=0.0007, seed=1080)
    out.normalize_peak(-2.0)
    return out, {
        "id": "aud02_mus_refugio07_respuesta",
        "categoria": "musica_contextual",
        "titulo": "Refugio 07 · Respuesta luminosa contenida (bucle 25,6 s)",
        "escena": "refugio_07",
        "bus": "Musica",
        "bpm": 75,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Piano de fieltro, viento madera, cuerda pulsada y cuerdas suaves en variante cálida de Última Señal",
    }


# ==============================================================================
# B. AMBIENTES POR ESCENARIO Y TRANSICIONES
# ==============================================================================

def build_amb_exterior_viento() -> tuple[StereoBuffer, dict]:
    """Ambiente exterior: viento húmedo en laderas, hojas y cable distante (24.0 s bucle)."""
    loop_sec = 24.0
    buf = StereoBuffer(loop_sec + 3.0)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=310.0, mod_hz=0.0833, amp=0.26, seed=2001), pan=-0.55)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=520.0, mod_hz=0.125, amp=0.19, seed=2002), pan=0.55)
    # Roce de vegetación / lluvia fina continua (solapada con cola extra)
    n = int(loop_sec * SR)
    fade_n = int(1.0 * SR)
    rng = random.Random(2003)
    raw_rain = [rng.uniform(-1.0, 1.0) * 0.045 for _ in range(n + fade_n)]
    rain = raw_rain[:n]
    for i in range(fade_n):
        a = i / fade_n
        rain[i] = rain[i] * a + raw_rain[n + i] * (1.0 - a)
    buf.add_mono(0.0, rain, pan=0.0)
    for td, pan in [(3.5, -0.45), (9.2, 0.38), (16.4, -0.30), (21.1, 0.45)]:
        buf.add_mono(td, synth_water_drip(920.0 + td * 15.0, vel=0.18), pan=pan)

    buf.apply_reverb(mix=0.30, decay=0.50, damping=0.42)
    out = buf.fold_loop_tail(loop_sec)
    out.normalize_peak(-6.5)
    return out, {
        "id": "aud02_amb_exterior_viento",
        "categoria": "ambiente_escenario",
        "titulo": "Ambiente Exterior · Laderas húmedas y viento (bucle 24 s)",
        "escena": "exterior",
        "bus": "Ambiente",
        "bpm": 0,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Viento de ladera estéreo, llovizna en follaje y gotas lejanas",
    }


def build_amb_almacen() -> tuple[StereoBuffer, dict]:
    """Ambiente Almacén (ámbar): ventilación tibia, metal y gotera (24.0 s bucle)."""
    loop_sec = 24.0
    buf = StereoBuffer(loop_sec + 3.0)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=145.0, mod_hz=0.0833, amp=0.34, seed=2010), pan=-0.20)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=230.0, mod_hz=0.125, amp=0.22, seed=2011), pan=0.25)
    for t_hit, pan in [(4.2, -0.45), (11.8, 0.40), (18.6, -0.32)]:
        buf.add_mono(t_hit, synth_industrial_hit(92.0, metallic=0.55, vel=0.09, seed=int(t_hit * 10)), pan=pan)
    for td in (2.0, 6.8, 14.2, 20.5):
        buf.add_mono(td, synth_water_drip(1180.0, vel=0.11), pan=0.35 if int(td) % 2 else -0.35)

    buf.apply_reverb(mix=0.38, decay=0.60, damping=0.45)
    out = buf.fold_loop_tail(loop_sec)
    out.normalize_peak(-7.0)
    return out, {
        "id": "aud02_amb_almacen",
        "categoria": "ambiente_escenario",
        "titulo": "Ambiente Almacén · Ventilación y estanterías (bucle 24 s)",
        "escena": "almacen",
        "bus": "Ambiente",
        "bpm": 0,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Ducto de aire tibio, crujidos metálicos distantes y gotera lenta",
    }


def build_amb_laboratorio() -> tuple[StereoBuffer, dict]:
    """Ambiente Laboratorio (verde): zumbido de monitores CRT y relés espaciados (24.0 s bucle)."""
    loop_sec = 24.0
    buf = StereoBuffer(loop_sec + 2.5)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=180.0, mod_hz=0.125, amp=0.22, seed=2020), pan=0.0)
    # Zumbido suave 120 Hz de transformador viejo
    hum = [0.022 * math.sin(TWO_PI * 120.0 * (i / SR)) + 0.010 * math.sin(TWO_PI * 240.0 * (i / SR)) for i in range(int(loop_sec * SR))]
    buf.add_mono(0.0, hum, pan=-0.10)
    buf.add_mono(0.0, synth_radio_static(loop_sec, amp=0.032, crackle=0.001, seed=2021), pan=0.18)
    for t_rel in (1.8, 5.4, 9.1, 13.7, 17.2, 21.4):
        buf.add_mono(t_rel, synth_relay_tick(vel=0.14, bright=2200.0, seed=int(t_rel * 13)), pan=-0.35 if int(t_rel) % 2 else 0.35)

    buf.apply_reverb(mix=0.30, decay=0.50, damping=0.48)
    out = buf.fold_loop_tail(loop_sec)
    out.normalize_peak(-7.0)
    return out, {
        "id": "aud02_amb_laboratorio",
        "categoria": "ambiente_escenario",
        "titulo": "Ambiente Laboratorio · Transformadores y CRT (bucle 24 s)",
        "escena": "laboratorio",
        "bus": "Ambiente",
        "bpm": 0,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Zumbido eléctrico suave, ventilación de consola y chasquidos de relé",
    }


def build_trans_entrada_bunker() -> tuple[StereoBuffer, dict]:
    """Transición entrada a búnker: compuerta hidráulica y cierre hermético (1.35 s)."""
    dur = 1.35
    buf = StereoBuffer(dur)
    buf.add_mono(0.02, synth_industrial_hit(62.0, metallic=0.55, vel=0.72, seed=2101), pan=-0.12)
    hiss = synth_wind_texture(0.95, center_hz=950.0, mod_hz=1.05, amp=0.30, seed=2102)
    for i in range(len(hiss)):
        hiss[i] *= math.exp(-(i / SR) * 3.2)
    buf.add_mono(0.10, hiss, pan=0.15)
    buf.add_mono(0.55, synth_industrial_hit(54.0, metallic=0.65, vel=0.80, seed=2103), pan=0.05)
    buf.add_mono(0.68, synth_relay_tick(vel=0.55, bright=1600.0, seed=2104), pan=0.0)
    buf.apply_reverb(mix=0.28, decay=0.45, damping=0.48)
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_trans_entrada_bunker",
        "categoria": "transicion",
        "titulo": "Transición · Entrada a búnker (compuerta 1,35 s)",
        "escena": "transicion",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 2,
        "instrumentacion": "Compuerta hidráulica pesada, descompresión breve y cierre metálico",
    }


def build_trans_salida_exterior() -> tuple[StereoBuffer, dict]:
    """Transición salida al exterior: pestillo y bocanada de aire de montaña (1.20 s)."""
    dur = 1.20
    buf = StereoBuffer(dur)
    buf.add_mono(0.02, synth_relay_tick(vel=0.70, bright=2100.0, seed=2110), pan=0.0)
    buf.add_mono(0.08, synth_industrial_hit(84.0, metallic=0.45, vel=0.55, seed=2111), pan=-0.10)
    air = synth_wind_texture(1.05, center_hz=460.0, mod_hz=0.95, amp=0.35, seed=2112)
    for i in range(len(air)):
        u = i / len(air)
        air[i] *= math.sin(math.pi * u) ** 0.8
    buf.add_mono(0.12, air, pan=0.0)
    buf.apply_reverb(mix=0.22, decay=0.40, damping=0.40)
    buf.normalize_peak(-2.2)
    return buf, {
        "id": "aud02_trans_salida_exterior",
        "categoria": "transicion",
        "titulo": "Transición · Salida al exterior (1,20 s)",
        "escena": "transicion",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 2,
        "instrumentacion": "Destrabe mecánico y apertura hacia aire húmedo de montaña",
    }


# ==============================================================================
# C. SFX SINCRONIZADOS DE COMBATE Y EL CONFINADO (ART-ENM-02)
#    No duplican dado.ogg, impacto_golpe.ogg, impacto_metal.ogg, acierto.ogg ni derrota.ogg
# ==============================================================================

def build_sfx_combate_impulso() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `impulso` (ms 0, ventana 225 ms): carga de arco del Medidor."""
    dur = 0.22
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_relay_tick(vel=0.72, bright=2400.0, seed=3001))
    n = int(0.19 * SR)
    arc = [0.0] * n
    ph = 0.0
    for i in range(n):
        u = i / n
        f = 420.0 + 980.0 * (u ** 1.3)
        ph += TWO_PI * f / SR
        arc[i] = math.sin(ph) * math.sin(math.pi * u) * 0.42
    buf.add_mono(0.015, arc)
    buf.normalize_peak(-1.8)
    return buf, {
        "id": "aud02_sfx_combate_impulso",
        "categoria": "combate_confinado",
        "titulo": "Combate · Impulso del Medidor (`impulso` @ 0 ms)",
        "marca_audio": "impulso",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Interruptor del medidor y descarga breve de condensador",
    }


def build_sfx_confinado_preparacion() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `preparacion` (ms 0, 270 ms): tensión de lona y hombro pesado."""
    dur = 0.27
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_paper_rustle(0.24, vel=0.72, seed=3010))
    n = int(0.25 * SR)
    creak = [0.0] * n
    ph = 0.0
    for i in range(n):
        u = i / n
        f = 78.0 + 48.0 * u
        ph += TWO_PI * f / SR
        creak[i] = math.tanh(math.sin(ph) * 1.4) * math.sin(math.pi * u) * 0.34
    buf.add_mono(0.01, creak)
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_confinado_preparacion",
        "categoria": "combate_confinado",
        "titulo": "Confinado · Preparación de carga (`preparacion` @ 0 ms)",
        "marca_audio": "preparacion",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Tensión de lona gruesa y desplazamiento hidráulico grave",
    }


def build_sfx_confinado_contacto() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `contacto` (65 ms desde `ataque`, cuadro 1): choque del brazo en cabestrillo."""
    dur = 0.26
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_industrial_hit(68.0, metallic=0.70, vel=0.88, seed=3020))
    buf.add_mono(0.01, synth_paper_rustle(0.14, vel=0.55, seed=3021))
    buf.normalize_peak(-1.5)
    return buf, {
        "id": "aud02_sfx_confinado_contacto",
        "categoria": "combate_confinado",
        "titulo": "Confinado · Contacto de ataque (`contacto` @ +65 ms)",
        "marca_audio": "contacto",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Peso sordo de cabestrillo y chasquido metálico de abrazadera (complementa a Nicolain)",
    }


def build_sfx_confinado_dano() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `dano` (ms 0, 255 ms): repliegue con vibración de cobre, sin voz humana."""
    dur = 0.25
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_industrial_hit(112.0, metallic=0.82, vel=0.72, seed=3030))
    buf.add_mono(0.03, synth_paper_rustle(0.18, vel=0.45, seed=3031))
    buf.normalize_peak(-1.8)
    return buf, {
        "id": "aud02_sfx_confinado_dano",
        "categoria": "combate_confinado",
        "titulo": "Confinado · Repliegue por daño (`dano` @ 0 ms)",
        "marca_audio": "dano",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Sacudida de cobre y lona al retroceder, sin gemido ni rasgos humanos",
    }


def build_sfx_combate_empate() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `defensa` (ms 0, 285 ms): empate y contención mutua."""
    dur = 0.28
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_footstep("concrete", 0, vel=0.58))
    buf.add_mono(0.04, synth_industrial_hit(140.0, metallic=0.50, vel=0.55, seed=3040))
    buf.add_mono(0.10, synth_paper_rustle(0.16, vel=0.48, seed=3041))
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_combate_empate",
        "categoria": "combate_confinado",
        "titulo": "Combate · Empate defensivo (`defensa` @ 0 ms)",
        "marca_audio": "defensa",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Afirmado de bota en hormigón y sujeción tensa del cabestrillo",
    }


def build_sfx_confinado_aro_suelo() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `aro_suelo` (360 ms desde `derrota`, cuadro 3): caída del aro metálico."""
    dur = 0.48
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_brass_ring_drop(520.0, vel=0.86, seed=3050))
    buf.normalize_peak(-1.5)
    return buf, {
        "id": "aud02_sfx_confinado_aro_suelo",
        "categoria": "combate_confinado",
        "titulo": "Confinado · Aro al suelo (`aro_suelo` @ +360 ms de derrota)",
        "marca_audio": "aro_suelo",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Resonancia y tres rebotes de abrazadera de latón sobre hormigón",
    }


def build_sfx_confinado_victoria_alza() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `victoria` del jefe (ms 0, 420 ms): el Confinado recupera altura."""
    dur = 0.42
    buf = StereoBuffer(dur)
    n = int(0.40 * SR)
    rng = random.Random(3060)
    lp = 0.0
    sw = [0.0] * n
    for i in range(n):
        u = i / n
        w = rng.uniform(-1.0, 1.0)
        lp = lp * 0.88 + w * 0.12
        sw[i] = lp * math.sin(math.pi * u) * 0.50
    buf.add_mono(0.0, sw)
    buf.add_mono(0.05, synth_industrial_hit(60.0, metallic=0.35, vel=0.60, seed=3061))
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_confinado_victoria_alza",
        "categoria": "combate_confinado",
        "titulo": "Confinado · Recupera postura (`victoria` @ 0 ms)",
        "marca_audio": "victoria",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Exhalación mecánica de fuelle y asentamiento pesado, sin voz humana",
    }


def build_sfx_combate_retirada() -> tuple[StereoBuffer, dict]:
    """ART-ENM-02 marca `retirada` (ms 0, 420 ms): giro y retroceso del Ingeniero."""
    dur = 0.42
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_paper_rustle(0.14, vel=0.52, seed=3070))
    buf.add_mono(0.04, synth_footstep("concrete", 0, vel=0.66))
    buf.add_mono(0.22, synth_footstep("concrete", 1, vel=0.54))
    buf.normalize_peak(-1.8)
    return buf, {
        "id": "aud02_sfx_combate_retirada",
        "categoria": "combate_confinado",
        "titulo": "Combate · Retirada (`retirada` @ 0 ms)",
        "marca_audio": "retirada",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Giro de equipo y dos pasos rápidos de retroceso sobre hormigón",
    }


# ==============================================================================
# D. CARTÓGRAFO, INTERFAZ Y FRECUENCIAS SINTONÍA (ART-UI-01)
# ==============================================================================

def _make_step(id_str: str, title: str, surface: str, variant: int) -> tuple[StereoBuffer, dict]:
    dur = 0.16
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_footstep(surface, variant, vel=0.72))
    buf.normalize_peak(-2.5)
    return buf, {
        "id": id_str,
        "categoria": "pasos_cartografo",
        "titulo": title,
        "marca_audio": "cuadro_0_o_3",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": f"Pisada sobre {'tierra húmeda' if surface == 'earth' else 'hormigón/rejilla'} para cuadros 0 y 3 (0/375 ms)",
    }


def build_sfx_medidor_alzar() -> tuple[StereoBuffer, dict]:
    """ART-UI-01 gesto `radio` (ms 0 -> contacto 400 ms): alzar el Medidor de campo."""
    dur = 0.36
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_paper_rustle(0.24, vel=0.58, seed=4001))
    buf.add_mono(0.24, synth_relay_tick(vel=0.68, bright=1850.0, seed=4002))
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_medidor_alzar",
        "categoria": "ui_sintonia",
        "titulo": "Cartógrafo · Alzar Medidor de campo (`radio` @ 0 ms)",
        "bus": "UI",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Roce de correa/lona y encaje metálico del mando antes del cuadro 2 (400 ms)",
    }


def build_sfx_interaccion_roce() -> tuple[StereoBuffer, dict]:
    """ART-UI-01 gesto `interaccion` (cuadro 2 ~286 ms): contacto con terminal/acceso."""
    dur = 0.22
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_paper_rustle(0.14, vel=0.45, seed=4010))
    buf.add_mono(0.05, synth_relay_tick(vel=0.62, bright=1550.0, seed=4011))
    buf.normalize_peak(-2.2)
    return buf, {
        "id": "aud02_sfx_interaccion_roce",
        "categoria": "ui_sintonia",
        "titulo": "Cartógrafo · Roce de interacción (cuadro 2 @ 286 ms)",
        "bus": "SFX",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Toque de guante sobre interruptor o puerta metálica",
    }


def build_ui_foco() -> tuple[StereoBuffer, dict]:
    """ART-UI-01 `Control.focus_entered`: clic suave de navegación."""
    dur = 0.065
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_relay_tick(vel=0.45, bright=1400.0, seed=4020))
    buf.normalize_peak(-6.0)
    return buf, {
        "id": "aud02_ui_foco",
        "categoria": "ui_sintonia",
        "titulo": "UI · Foco de teclado (`focus_entered`)",
        "bus": "UI",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Muesca suave de dial de baquelita para navegación sin fatiga",
    }


def build_ui_confirmar() -> tuple[StereoBuffer, dict]:
    """ART-UI-01 `Button.pressed`: confirmación mecánica de taller."""
    dur = 0.11
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_relay_tick(vel=0.78, bright=2100.0, seed=4030))
    buf.add_mono(0.025, synth_relay_tick(vel=0.42, bright=1200.0, seed=4031))
    buf.normalize_peak(-2.2)
    return buf, {
        "id": "aud02_ui_confirmar",
        "categoria": "ui_sintonia",
        "titulo": "UI · Confirmar botón (`Button.pressed`)",
        "bus": "UI",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Pulsador físico de consola retrofuturista",
    }


def build_ui_mochila(abrir: bool) -> tuple[StereoBuffer, dict]:
    """ART-UI-01 Inventario: abrir o cerrar mochila."""
    dur = 0.24 if abrir else 0.22
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_paper_rustle(dur - 0.03, vel=0.68, seed=4040 if abrir else 4045))
    if abrir:
        buf.add_mono(0.08, synth_sia_chime(1320.0, 0.12, vel=0.22), pan=0.0)
    else:
        buf.add_mono(0.11, synth_relay_tick(vel=0.58, bright=1500.0, seed=4046))
    buf.normalize_peak(-2.2)
    return buf, {
        "id": "aud02_ui_mochila_abrir" if abrir else "aud02_ui_mochila_cerrar",
        "categoria": "ui_sintonia",
        "titulo": "UI · Mochila abrir" if abrir else "UI · Mochila cerrar",
        "bus": "UI",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Lona de mochila y hebilla/lata de suministros",
    }


def build_ui_documento_papel() -> tuple[StereoBuffer, dict]:
    """Lectura de documento D01-D03 o Folio: roce de papel y sello."""
    dur = 0.28
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_paper_rustle(0.24, vel=0.76, seed=4050))
    buf.add_mono(0.15, synth_industrial_hit(145.0, metallic=0.10, vel=0.35, seed=4051))
    buf.normalize_peak(-2.2)
    return buf, {
        "id": "aud02_ui_documento_papel",
        "categoria": "ui_sintonia",
        "titulo": "UI · Documento de archivo (D01–D03)",
        "bus": "UI",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Hoja de expediente archivado y golpe suave de tampón",
    }


def build_ui_radio_aviso() -> tuple[StereoBuffer, dict]:
    """ART-UI-01 aviso de radio pendiente (1 vez al entrar al exterior; distinto de MGS)."""
    dur = 0.38
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_radio_static(0.32, amp=0.18, crackle=0.008, seed=4060))
    buf.add_mono(0.04, synth_sia_chime(note_hz("A4"), 0.16, vel=0.65), pan=0.0)
    buf.add_mono(0.15, synth_sia_chime(note_hz("D5"), 0.20, vel=0.58), pan=0.0)
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_ui_radio_aviso",
        "categoria": "ui_sintonia",
        "titulo": "Sintonía · Aviso único de mensaje pendiente",
        "bus": "Sintonia",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Ráfaga breve de onda corta y doble pulso cálido de aviso (no imita Codec)",
    }


def build_sfx_emergencia_555() -> tuple[StereoBuffer, dict]:
    """Frecuencia 55.5 Emergencia: baliza funcional de dos tonos."""
    dur = 1.10
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_radio_static(dur, amp=0.12, crackle=0.005, seed=4070))
    buf.add_mono(0.06, synth_utopia_organ(660.0, 0.34, vel=0.58))
    buf.add_mono(0.46, synth_utopia_organ(520.0, 0.44, vel=0.58))
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_emergencia_555",
        "categoria": "ui_sintonia",
        "titulo": "Sintonía · Baliza de Emergencia (55.5)",
        "bus": "Sintonia",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Dos tonos industriales funcionales sobre portadora de retransmisor",
    }


def build_sfx_estatica_fuerte() -> tuple[StereoBuffer, dict]:
    """Frecuencia `--.-` Señal desconocida: estática modulada con portadora fantasma."""
    dur = 1.70
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_radio_static(dur, amp=0.42, crackle=0.016, seed=4080))
    n = int(dur * SR)
    ghost = [0.0] * n
    ph = 0.0
    for i in range(n):
        t = i / SR
        f = 740.0 + 180.0 * math.sin(TWO_PI * 0.9 * t)
        ph += TWO_PI * f / SR
        env = 0.5 * (1.0 - math.cos(TWO_PI * t / dur)) * (0.4 + 0.6 * abs(math.sin(TWO_PI * 1.4 * t)))
        ghost[i] = math.sin(ph) * env * 0.14
    buf.add_mono(0.0, ghost)
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_estatica_fuerte",
        "categoria": "ui_sintonia",
        "titulo": "Sintonía · Señal desconocida (`--.-`)",
        "bus": "Sintonia",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Estática intensa de onda corta y deriva inestable sin identidad confirmada",
    }


def build_sfx_refugio07_onda() -> tuple[StereoBuffer, dict]:
    """Frecuencia `07.0` Refugio 07: onda limpia y dos pulsos armónicos humanos-inciertos."""
    dur = 1.50
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_radio_static(dur, amp=0.05, crackle=0.001, seed=4090))
    buf.add_mono(0.08, synth_woodwind(note_hz("D5"), 0.45, vel=0.52))
    buf.add_mono(0.56, synth_woodwind(note_hz("A4"), 0.65, vel=0.58))
    buf.add_mono(0.56, synth_felt_piano(note_hz("D4"), 0.75, vel=0.45, seed=4091))
    buf.apply_reverb(mix=0.20, decay=0.40, damping=0.40)
    buf.normalize_peak(-2.0)
    return buf, {
        "id": "aud02_sfx_refugio07_onda",
        "categoria": "ui_sintonia",
        "titulo": "Sintonía · Onda de Refugio 07 (`07.0`)",
        "bus": "Sintonia",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Portadora limpia y dos pulsos armónicos cálidos sin rostro ni voz confirmada",
    }


def main() -> None:
    os.makedirs(MASTERS_DIR, exist_ok=True)
    builders = [
        build_mus_exterior_exploracion,
        build_mus_ingeniero_motivo,
        build_mus_almacen_pulso,
        build_mus_laboratorio_pulso,
        build_mus_combate_confinado,
        build_mus_victoria_estacion,
        build_mus_derrota_expedicion,
        build_mus_epilogo_silencio,
        build_mus_refugio07_respuesta,
        build_amb_exterior_viento,
        build_amb_almacen,
        build_amb_laboratorio,
        build_trans_entrada_bunker,
        build_trans_salida_exterior,
        build_sfx_combate_impulso,
        build_sfx_confinado_preparacion,
        build_sfx_confinado_contacto,
        build_sfx_confinado_dano,
        build_sfx_combate_empate,
        build_sfx_confinado_aro_suelo,
        build_sfx_confinado_victoria_alza,
        build_sfx_combate_retirada,
        lambda: _make_step("aud02_sfx_paso_tierra_a", "Cartógrafo · Paso tierra húmeda A (0 ms)", "earth", 0),
        lambda: _make_step("aud02_sfx_paso_tierra_b", "Cartógrafo · Paso tierra húmeda B (375 ms)", "earth", 1),
        lambda: _make_step("aud02_sfx_paso_hormigon_a", "Cartógrafo · Paso hormigón interior A (0 ms)", "concrete", 0),
        lambda: _make_step("aud02_sfx_paso_hormigon_b", "Cartógrafo · Paso hormigón interior B (375 ms)", "concrete", 1),
        build_sfx_medidor_alzar,
        build_sfx_interaccion_roce,
        build_ui_foco,
        build_ui_confirmar,
        lambda: build_ui_mochila(True),
        lambda: build_ui_mochila(False),
        build_ui_documento_papel,
        build_ui_radio_aviso,
        build_sfx_emergencia_555,
        build_sfx_estatica_fuerte,
        build_sfx_refugio07_onda,
    ]
    manifest = []
    for fn in builders:
        buf, meta = fn()
        wav_name = f"{meta['id']}.wav"
        wav_path = os.path.join(MASTERS_DIR, wav_name)
        is_mono = meta["canales"] == 1
        buf.save_wav(wav_path, mono=is_mono)
        meta["wav_maestro"] = f"assets/audio/aud_02/maestros/{wav_name}"
        meta["ogg_godot"] = f"assets/audio/aud_02/ogg/{meta['id']}.ogg"
        meta["herramienta"] = "Python 3.11.3 + matnichan_dsp.py + generar_fase2.py (síntesis original local)"
        meta["licencia"] = "Original del proyecto (AUD-02 / MATNICHAN, libre de derechos de terceros)"
        manifest.append(meta)
        print(f"[OK] {wav_name} ({meta['duracion_s']:.2f}s, {'mono' if is_mono else 'estéreo'})", flush=True)

    with open(CATALOG_PATH, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    print(f"[OK] Catálogo AUD-02 guardado en {CATALOG_PATH}", flush=True)


if __name__ == "__main__":
    main()
