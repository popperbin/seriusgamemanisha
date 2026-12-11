"""Generador reproducible de los prototipos de audio de Fase 1 (AUD-01).

Produce maestros WAV PCM (44.1 kHz, 16-bit) en `assets/audio/aud_01/maestros/`
y un manifiesto JSON con metadatos de síntesis, parámetros, duración y licencias.

Uso:
    python tools/audio/generar_fase1.py
"""

from __future__ import annotations

import json
import math
import os
import random

from matnichan_dsp import (
    SR,
    StereoBuffer,
    note_hz,
    synth_analog_lead,
    synth_analog_pad,
    synth_felt_piano,
    synth_industrial_hit,
    synth_plucked_string,
    synth_radio_static,
    synth_relay_tick,
    synth_sia_chime,
    synth_tube_bass,
    synth_utopia_organ,
    synth_warm_strings,
    synth_wind_texture,
    synth_woodwind,
)


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MASTERS_DIR = os.path.join(ROOT_DIR, "assets", "audio", "aud_01", "maestros")


def _add_chord_pad(buf: StereoBuffer, start: float, notes: list[str], dur: float, synth_fn, pan_spread: float = 0.35, **kwargs) -> None:
    count = max(1, len(notes) - 1)
    for idx, n in enumerate(notes):
        pan = -pan_spread + (2.0 * pan_spread * idx / count) if len(notes) > 1 else 0.0
        buf.add_mono(start, synth_fn(note_hz(n), dur, **kwargs), pan=pan)


def build_dir_a_jrpg_acustico() -> tuple[StereoBuffer, dict]:
    """Dirección A: JRPG orquestal y acústico (80 BPM, 8 compases = 24.0 s bucle)."""
    loop_sec = 24.0
    beat = 0.75  # 80 BPM
    buf = StereoBuffer(loop_sec + 3.0)

    progression = [
        ("D3", ["D4", "F4", "A4", "E5"]),
        ("Bb2", ["D4", "F4", "A4", "D5"]),
        ("G2", ["D4", "G4", "Bb4", "D5"]),
        ("A2", ["C#4", "E4", "A4", "D5"]),
        ("D3", ["D4", "F4", "A4", "E5"]),
        ("F3", ["C4", "F4", "A4", "C5"]),
        ("G2", ["D4", "G4", "Bb4", "D5"]),
        ("A2", ["C#4", "E4", "G4", "A4"]),
    ]

    for bar, (bass, arp) in enumerate(progression):
        t0 = bar * 4.0 * beat
        # Bajo de cuerda cálido y cama armónica
        buf.add_mono(t0, synth_warm_strings(note_hz(bass), 3.7 * beat, vel=0.52, attack=0.45, release=0.7), pan=-0.1)
        _add_chord_pad(buf, t0, arp[:3], 3.5 * beat, synth_warm_strings, pan_spread=0.45, vel=0.32, attack=0.5, release=0.7)

        # Arpegio de cuerda pulsada (8 corcheas por compás)
        pattern = [0, 1, 2, 3, 2, 1, 2, 3]
        for step, p_idx in enumerate(pattern):
            t = t0 + step * 0.5 * beat
            vel = 0.62 if step % 2 == 0 else 0.46
            buf.add_mono(
                t,
                synth_plucked_string(note_hz(arp[p_idx]), 0.95 * beat, vel=vel, brightness=0.42, seed=bar * 10 + step),
                pan=-0.28 + 0.15 * (step % 3),
            )

        # Piano de fieltro acentuando tiempos 1 y 3
        buf.add_mono(t0, synth_felt_piano(note_hz(bass), 1.8 * beat, vel=0.55, seed=bar), pan=0.15)
        buf.add_mono(t0 + 2.0 * beat, synth_felt_piano(note_hz(arp[2]), 1.6 * beat, vel=0.42, seed=bar + 30), pan=0.22)

    # Melodía en viento madera sobre los 8 compases
    melody = [
        (0.5, "A4", 1.5), (2.0, "F4", 1.0), (3.0, "E4", 1.0),
        (4.0, "D4", 2.5), (6.5, "F4", 0.75), (7.25, "G4", 0.75),
        (8.0, "Bb4", 2.0), (10.0, "A4", 1.0), (11.0, "G4", 1.0),
        (12.0, "E4", 3.0),
        (16.5, "A4", 1.5), (18.0, "C5", 1.0), (19.0, "A4", 1.0),
        (20.0, "F4", 2.0), (22.0, "G4", 1.0), (23.0, "A4", 1.0),
        (24.0, "Bb4", 1.5), (25.5, "A4", 1.0), (26.5, "G4", 1.5),
        (28.0, "E4", 3.2),
    ]
    for b_pos, note, b_dur in melody:
        buf.add_mono(b_pos * beat, synth_woodwind(note_hz(note), b_dur * beat, vel=0.68), pan=0.06)

    buf.apply_reverb(mix=0.28, decay=0.56, damping=0.42)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.14, hiss_level=0.0008, seed=101)
    out.normalize_peak(-1.8)
    meta = {
        "id": "dir_A_jrpg_acustico",
        "categoria": "direccion_musical",
        "titulo": "Dirección A · JRPG orquestal y acústico",
        "bpm": 80,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Cuerda pulsada Karplus-Strong, viento madera, piano de fieltro, sección de cuerdas cálidas",
    }
    return out, meta


def build_dir_b_retrofuturismo_industrial() -> tuple[StereoBuffer, dict]:
    """Dirección B: Retrofuturismo analógico e industrial (96 BPM, 8 compases = 20.0 s bucle)."""
    loop_sec = 20.0
    beat = 0.625  # 96 BPM -> 2.5 s/compás
    buf = StereoBuffer(loop_sec + 3.0)

    chords = [
        ("D2", ["D3", "A3", "E4"]),
        ("D2", ["D3", "A3", "F4"]),
        ("C2", ["C3", "G3", "E4"]),
        ("Bb1", ["Bb2", "F3", "D4"]),
        ("D2", ["D3", "A3", "E4"]),
        ("F2", ["F3", "C4", "A4"]),
        ("G2", ["G3", "D4", "Bb4"]),
        ("A1", ["A2", "E3", "C#4"]),
    ]

    for bar, (bass, pad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        _add_chord_pad(buf, t0, pad, 3.8 * beat, synth_analog_pad, pan_spread=0.42, vel=0.52, cutoff=980.0, wow=0.0034)

        # Pulso industrial contenido: golpe mecánico en 1 y 3, relé en 2 y 4 + semicorchea en compases pares
        buf.add_mono(t0, synth_industrial_hit(74.0, metallic=0.35, vel=0.58, seed=bar), pan=-0.05)
        buf.add_mono(t0 + 2.0 * beat, synth_industrial_hit(88.0, metallic=0.52, vel=0.42, seed=bar + 20), pan=0.08)
        for sub in range(8):
            ts = t0 + sub * 0.5 * beat
            bright = 2100.0 if sub % 2 == 0 else 1350.0
            vel = 0.45 if sub in (2, 6) else 0.24
            buf.add_mono(ts, synth_relay_tick(vel=vel, bright=bright, seed=bar * 16 + sub), pan=-0.22 if sub % 2 else 0.22)

        # Bajo de válvula en patrón pulsante de corcheas
        for step in range(8):
            tb = t0 + step * 0.5 * beat
            vel = 0.72 if step % 2 == 0 else 0.42
            buf.add_mono(tb, synth_tube_bass(note_hz(bass), 0.42 * beat, vel=vel), pan=0.0)

    # Frase analógica retrofuturista
    lead = [
        (0.0, "A4", 1.5), (1.5, "F4", 0.5), (2.0, "E4", 1.5),
        (4.0, "D4", 2.0), (6.5, "E4", 0.75), (7.25, "F4", 0.75),
        (8.0, "G4", 1.5), (9.5, "E4", 0.5), (10.0, "C4", 1.5),
        (12.0, "D4", 3.0),
        (16.0, "A4", 1.5), (17.5, "Bb4", 0.5), (18.0, "A4", 1.5),
        (20.0, "C5", 2.0), (22.5, "A4", 1.0),
        (24.0, "G4", 1.5), (25.5, "F4", 0.5), (26.0, "E4", 1.5),
        (28.0, "C#4", 2.8),
    ]
    for b_pos, note, b_dur in lead:
        t = b_pos * beat
        sig = synth_analog_lead(note_hz(note), b_dur * beat, vel=0.58, cutoff=1750.0)
        buf.add_mono(t, sig, pan=-0.14)
        # Eco de cinta suave a 3/4 de negra
        buf.add_mono(t + 0.75 * beat, sig, pan=0.28, gain=0.24)

    buf.apply_reverb(mix=0.22, decay=0.48, damping=0.52)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.34, hiss_level=0.0024, seed=202)
    out.normalize_peak(-1.6)
    meta = {
        "id": "dir_B_retrofuturismo_industrial",
        "categoria": "direccion_musical",
        "titulo": "Dirección B · Retrofuturismo analógico e industrial",
        "bpm": 96,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Polisinte analógico con deriva de cinta, bajo de válvula, percusión de relé y metal amortiguado",
    }
    return out, meta


def build_dir_c_ambiental_melancolico() -> tuple[StereoBuffer, dict]:
    """Dirección C: Exploración melancólica y ambiental (24.0 s bucle continuo)."""
    loop_sec = 24.0
    buf = StereoBuffer(loop_sec + 4.0)

    # Paisaje de viento húmedo en laderas y resonancia de hormigón
    wind_l = synth_wind_texture(loop_sec, center_hz=340.0, mod_hz=0.0833, amp=0.19, seed=301)
    wind_r = synth_wind_texture(loop_sec, center_hz=410.0, mod_hz=0.125, amp=0.17, seed=302)
    buf.add_mono(0.0, wind_l, pan=-0.55)
    buf.add_mono(0.0, wind_r, pan=0.55)

    # Dron lento de estación dormida (Re2 y La2 con respiración lenta)
    buf.add_mono(0.0, synth_analog_pad(note_hz("D2"), 12.0, vel=0.42, cutoff=420.0, wow=0.0018), pan=-0.12)
    buf.add_mono(11.0, synth_analog_pad(note_hz("D2"), 12.5, vel=0.42, cutoff=450.0, wow=0.0018), pan=0.12)
    buf.add_mono(2.0, synth_warm_strings(note_hz("A2"), 9.0, vel=0.30, attack=2.2, release=2.2), pan=0.22)
    buf.add_mono(13.5, synth_warm_strings(note_hz("F3"), 8.5, vel=0.28, attack=2.0, release=2.2), pan=-0.22)

    # Notas aisladas de piano de fieltro y campana lejana (espacios amplios)
    sparse_notes = [
        (1.2, "A4", 2.2, -0.25, 0.50),
        (4.0, "F4", 2.4, 0.25, 0.44),
        (7.5, "E4", 2.8, -0.15, 0.40),
        (12.2, "D5", 2.0, 0.30, 0.36),
        (15.0, "A4", 2.6, -0.22, 0.45),
        (18.5, "E4", 2.4, 0.18, 0.40),
        (21.2, "D4", 2.4, 0.0, 0.48),
    ]
    for t, n, d, pan, vel in sparse_notes:
        buf.add_mono(t, synth_felt_piano(note_hz(n), d, vel=vel, seed=int(t * 10)), pan=pan)
        if t in (1.2, 12.2, 18.5):
            buf.add_mono(t + 0.04, synth_sia_chime(note_hz(n) * 2.0, 1.4, vel=0.16, degraded=False), pan=-pan)

    buf.apply_reverb(mix=0.44, decay=0.68, damping=0.35)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.18, hiss_level=0.0015, seed=303)
    out.normalize_peak(-2.2)
    meta = {
        "id": "dir_C_ambiental_melancolico",
        "categoria": "direccion_musical",
        "titulo": "Dirección C · Exploración melancólica y ambiental",
        "bpm": 0,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Viento filtrado en laderas, dron de hormigón en Re2, piano espaciado y armónicos lejanos",
    }
    return out, meta


# Motivo principal de MATNICHAN («Última Señal», en Re menor):
# Frase A: D4 - A4 - Bb4 - A4 - F4 - E4 - D4
# Frase B: D4 - F4 - G4 - A4 - C5 - A4 - E4 - D4
_MAIN_MOTIF_EVENTS = [
    # Compases 1-4 (pregunta)
    (0.0, "D4", 1.5), (1.5, "A4", 1.5), (3.0, "Bb4", 1.0),
    (4.0, "A4", 2.0), (6.0, "F4", 1.0), (7.0, "E4", 1.0),
    (8.0, "D4", 3.5), (11.5, "E4", 0.5),
    (12.0, "F4", 2.0), (14.0, "E4", 2.0),
    # Compases 5-8 (respuesta)
    (16.0, "D4", 1.0), (17.0, "F4", 1.0), (18.0, "G4", 1.0), (19.0, "A4", 1.0),
    (20.0, "C5", 2.0), (22.0, "A4", 2.0),
    (24.0, "Bb4", 1.5), (25.5, "A4", 0.5), (26.0, "G4", 1.0), (27.0, "F4", 1.0),
    (28.0, "E4", 3.5),
    # Compases 9-12 (eco íntimo y retorno al umbral)
    (32.0, "D4", 1.5), (33.5, "A4", 1.5), (35.0, "F4", 1.0),
    (36.0, "E4", 2.5), (38.5, "D4", 1.5),
    (40.0, "F4", 2.0), (42.0, "G4", 2.0),
    (44.0, "A4", 3.5),
]

_MAIN_CHORDS = [
    ("D3", ["D4", "F4", "A4"]),
    ("Bb2", ["D4", "F4", "Bb4"]),
    ("G2", ["D4", "G4", "Bb4"]),
    ("A2", ["C#4", "E4", "A4"]),
    ("D3", ["D4", "F4", "A4"]),
    ("F3", ["C4", "F4", "A4"]),
    ("G2", ["D4", "G4", "Bb4"]),
    ("A2", ["C#4", "E4", "A4"]),
    ("Bb2", ["D4", "F4", "Bb4"]),
    ("C3", ["C4", "E4", "G4"]),
    ("G2", ["D4", "G4", "Bb4"]),
    ("A2", ["C#4", "E4", "A4"]),
]


def build_tema_principal_p1_camara() -> tuple[StereoBuffer, dict]:
    """Tema principal Propuesta 1: Cámara JRPG y acústico (80 BPM, 12 compases = 36.0 s)."""
    loop_sec = 36.0
    beat = 0.75
    buf = StereoBuffer(loop_sec + 3.5)

    for bar, (bass, triad) in enumerate(_MAIN_CHORDS):
        t0 = bar * 4.0 * beat
        _add_chord_pad(buf, t0, triad, 3.6 * beat, synth_warm_strings, pan_spread=0.45, vel=0.34, attack=0.45, release=0.75)
        buf.add_mono(t0, synth_warm_strings(note_hz(bass), 3.7 * beat, vel=0.50, attack=0.4, release=0.7), pan=-0.05)

        # Arpegio acústico de taller
        arp_seq = [bass, triad[0], triad[1], triad[2], triad[1], triad[0], triad[1], triad[2]]
        for step, n in enumerate(arp_seq):
            buf.add_mono(
                t0 + step * 0.5 * beat,
                synth_plucked_string(note_hz(n), 0.9 * beat, vel=0.54 if step % 2 == 0 else 0.40, brightness=0.38, seed=bar * 8 + step),
                pan=-0.26 + 0.08 * (step % 4),
            )
        # Pulso discreto de medidor de campo en el último tercio
        if bar >= 8:
            buf.add_mono(t0 + 1.0 * beat, synth_relay_tick(vel=0.22, bright=1500.0, seed=bar), pan=0.32)
            buf.add_mono(t0 + 3.0 * beat, synth_relay_tick(vel=0.18, bright=1500.0, seed=bar + 50), pan=0.32)

    for b_pos, note, b_dur in _MAIN_MOTIF_EVENTS:
        t = b_pos * beat
        buf.add_mono(t, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.78, seed=int(b_pos * 4)), pan=-0.08)
        if 16.0 <= b_pos < 32.0:
            buf.add_mono(t, synth_woodwind(note_hz(note), b_dur * beat, vel=0.56), pan=0.14)

    buf.apply_reverb(mix=0.30, decay=0.58, damping=0.40)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.16, hiss_level=0.0009, seed=401)
    out.normalize_peak(-1.6)
    meta = {
        "id": "tema_principal_p1_camara",
        "categoria": "tema_principal",
        "titulo": "Tema Principal · Propuesta 1 (Cámara JRPG / Dirección A)",
        "bpm": 80,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Piano de fieltro, viento madera, cuerda pulsada acústica y cuerdas de cámara",
    }
    return out, meta


def build_tema_principal_p2_analogico() -> tuple[StereoBuffer, dict]:
    """Tema principal Propuesta 2: Retrofuturismo analógico e industrial (80 BPM, 12 compases = 36.0 s)."""
    loop_sec = 36.0
    beat = 0.75
    buf = StereoBuffer(loop_sec + 3.5)

    for bar, (bass, triad) in enumerate(_MAIN_CHORDS):
        t0 = bar * 4.0 * beat
        _add_chord_pad(buf, t0, triad, 3.8 * beat, synth_analog_pad, pan_spread=0.45, vel=0.46, cutoff=1050.0, wow=0.0032)

        # Bajo de válvula en negras firmes
        for q in range(4):
            buf.add_mono(t0 + q * beat, synth_tube_bass(note_hz(bass), 0.78 * beat, vel=0.66 if q % 2 == 0 else 0.48), pan=0.0)

        # Relé y golpe metálico suave desde el compás 4
        if bar >= 4:
            buf.add_mono(t0, synth_industrial_hit(72.0, metallic=0.30, vel=0.45, seed=bar), pan=-0.06)
            buf.add_mono(t0 + 2.0 * beat, synth_industrial_hit(90.0, metallic=0.45, vel=0.30, seed=bar + 40), pan=0.10)
        for step in range(8):
            buf.add_mono(t0 + step * 0.5 * beat, synth_relay_tick(vel=0.25 if step % 2 == 0 else 0.14, bright=1650.0, seed=bar * 11 + step), pan=0.25 if step % 2 else -0.25)

    # Lecho muy suave de estática modulada
    buf.add_mono(0.0, synth_radio_static(loop_sec, amp=0.032, crackle=0.002, seed=402), pan=0.0)

    for b_pos, note, b_dur in _MAIN_MOTIF_EVENTS:
        t = b_pos * beat
        lead = synth_analog_lead(note_hz(note), b_dur * beat, vel=0.68, cutoff=1850.0)
        buf.add_mono(t, lead, pan=-0.10)
        buf.add_mono(t + 0.75 * beat, lead, pan=0.28, gain=0.22)

    buf.apply_reverb(mix=0.25, decay=0.52, damping=0.48)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.34, hiss_level=0.0022, seed=403)
    out.normalize_peak(-1.6)
    meta = {
        "id": "tema_principal_p2_analogico",
        "categoria": "tema_principal",
        "titulo": "Tema Principal · Propuesta 2 (Analógico / Dirección B)",
        "bpm": 80,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Polisinte de cinta, lead analógico con eco, bajo de válvula, relés y portadora",
    }
    return out, meta


def build_tema_principal_p3_sintesis() -> tuple[StereoBuffer, dict]:
    """Tema principal Propuesta 3: Fusión coherente A+B+C (Identidad MATNICHAN recomendada, 36.0 s)."""
    loop_sec = 36.0
    beat = 0.75
    buf = StereoBuffer(loop_sec + 3.5)

    # C: lecho de viento húmedo de montaña y zumbido sutil de hormigón
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=360.0, mod_hz=0.0833, amp=0.11, seed=501), pan=-0.45)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=420.0, mod_hz=0.125, amp=0.10, seed=502), pan=0.45)

    for bar, (bass, triad) in enumerate(_MAIN_CHORDS):
        t0 = bar * 4.0 * beat
        # Compases 0-3: espacio íntimo (A+C)
        # Compases 4-7: entra el pulso analógico y el bajo (B) con las cuerdas (A)
        # Compases 8-11: síntesis plena y retorno suave al bucle
        _add_chord_pad(buf, t0, triad, 3.7 * beat, synth_analog_pad, pan_spread=0.40, vel=0.32 if bar < 4 else 0.40, cutoff=920.0, wow=0.0024)
        _add_chord_pad(buf, t0, triad, 3.6 * beat, synth_warm_strings, pan_spread=0.48, vel=0.26 if bar < 4 else 0.34, attack=0.5, release=0.7)

        for step in range(8):
            note = triad[step % 3] if step > 0 else bass
            buf.add_mono(
                t0 + step * 0.5 * beat,
                synth_plucked_string(note_hz(note), 0.9 * beat, vel=0.46 if step % 2 == 0 else 0.34, brightness=0.40, seed=bar * 12 + step),
                pan=-0.24 + 0.08 * (step % 4),
            )

        if bar >= 4:
            buf.add_mono(t0, synth_tube_bass(note_hz(bass), 1.8 * beat, vel=0.60), pan=0.0)
            buf.add_mono(t0 + 2.0 * beat, synth_tube_bass(note_hz(bass), 1.8 * beat, vel=0.52), pan=0.0)
            buf.add_mono(t0, synth_industrial_hit(70.0, metallic=0.28, vel=0.38, seed=bar), pan=-0.06)
            for q in range(4):
                buf.add_mono(t0 + q * beat, synth_relay_tick(vel=0.20, bright=1550.0, seed=bar * 4 + q), pan=0.28)

    for b_pos, note, b_dur in _MAIN_MOTIF_EVENTS:
        t = b_pos * beat
        buf.add_mono(t, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.72, seed=int(b_pos * 5)), pan=-0.10)
        if b_pos < 16.0:
            buf.add_mono(t, synth_woodwind(note_hz(note), b_dur * beat, vel=0.44), pan=0.14)
        elif b_pos < 32.0:
            buf.add_mono(t, synth_woodwind(note_hz(note), b_dur * beat, vel=0.48), pan=0.16)
            buf.add_mono(t, synth_analog_lead(note_hz(note), b_dur * beat, vel=0.34, cutoff=1500.0), pan=-0.20)
        else:
            # Despedida suave en piano y eco analógico tenue
            buf.add_mono(t + 0.75 * beat, synth_felt_piano(note_hz(note), b_dur * beat, vel=0.24, seed=99), pan=0.24)

    buf.apply_reverb(mix=0.31, decay=0.60, damping=0.40)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.24, hiss_level=0.0014, seed=503)
    out.normalize_peak(-1.5)
    meta = {
        "id": "tema_principal_p3_sintesis",
        "categoria": "tema_principal",
        "titulo": "Tema Principal · Propuesta 3 (Fusión A+B+C · Recomendada)",
        "bpm": 80,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Viento/hormigón (C) + piano de fieltro, cuerda pulsada y madera (A) + bajo de válvula y polisinte (B)",
    }
    return out, meta


def build_sia_firma_son02() -> tuple[StereoBuffer, dict]:
    """SON-02: Firma acústica de SIA (3 notas cálidas comerciales, mono, < 1.5 s)."""
    dur = 1.15
    buf = StereoBuffer(dur)
    # 3 notas cálidas ascendentes: F4 -> A4 -> C5, con halo E5 sutil en la tercera
    notes = [(0.04, "F4", 0.24, 0.78), (0.25, "A4", 0.24, 0.84), (0.46, "C5", 0.46, 0.92)]
    for t, n, d, vel in notes:
        buf.add_mono(t, synth_sia_chime(note_hz(n), d, vel=vel, degraded=False, seed=11), pan=0.0)
    buf.add_mono(0.46, synth_sia_chime(note_hz("E5"), 0.44, vel=0.22, degraded=False, seed=12), pan=0.0)
    buf.apply_reverb(mix=0.14, decay=0.32, damping=0.55)
    buf.apply_tape_character(warmth=0.18, hiss_level=0.0005, seed=601)
    buf.normalize_peak(-1.5)
    meta = {
        "id": "sia_firma_son02",
        "categoria": "institucion_sia",
        "titulo": "SIA · Firma acústica comercial (SON-02)",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Campana eléctrica cálida de tres notas (Fa4-La4-Do5) para Sintonía 88.0 y timbre de dispensador",
    }
    return buf, meta


def build_sia_modulo_degradado() -> tuple[StereoBuffer, dict]:
    """Variante de SIA 88.4 / módulo local envejecido tras El Silencio (mono, < 1.5 s)."""
    dur = 1.25
    buf = StereoBuffer(dur)
    buf.add_mono(0.0, synth_relay_tick(vel=0.45, bright=1400.0, seed=602), pan=0.0)
    notes = [(0.06, "F4", 0.24, 0.72), (0.28, "A4", 0.24, 0.76), (0.50, "C5", 0.48, 0.80)]
    for idx, (t, n, d, vel) in enumerate(notes):
        buf.add_mono(t, synth_sia_chime(note_hz(n), d, vel=vel, degraded=True, seed=20 + idx), pan=0.0)
    buf.add_mono(0.0, synth_radio_static(dur, amp=0.09, crackle=0.006, seed=603), pan=0.0)
    buf.apply_tape_character(warmth=0.40, hiss_level=0.0025, seed=604)
    buf.normalize_peak(-1.5)
    meta = {
        "id": "sia_modulo_degradado",
        "categoria": "institucion_sia",
        "titulo": "SIA · Módulo local degradado (88.4)",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Firma de SIA filtrada por altavoz antiguo con caída de cinta y estática leve",
    }
    return buf, meta


def build_sia_espera_bucle() -> tuple[StereoBuffer, dict]:
    """Melodía de espera institucional de SIA (90 BPM, 6 compases = 16.0 s bucle)."""
    loop_sec = 16.0
    beat = 60.0 / 90.0  # 0.6666667 s
    buf = StereoBuffer(loop_sec + 2.5)
    chords = [
        ("F3", ["A3", "C4", "E4", "G4"]),
        ("D3", ["F3", "A3", "C4", "E4"]),
        ("Bb2", ["D3", "F3", "A3", "C4"]),
        ("C3", ["E3", "G3", "Bb3", "D4"]),
        ("F3", ["A3", "C4", "E4", "G4"]),
        ("C3", ["E3", "G3", "Bb3", "C4"]),
    ]
    for bar, (bass, voicing) in enumerate(chords):
        t0 = bar * 4.0 * beat
        buf.add_mono(t0, synth_tube_bass(note_hz(bass), 1.8 * beat, vel=0.52), pan=0.0)
        buf.add_mono(t0 + 2.0 * beat, synth_tube_bass(note_hz(bass), 1.6 * beat, vel=0.45), pan=0.0)
        for q in (0.0, 1.5, 2.5):
            _add_chord_pad(buf, t0 + q * beat, voicing, 1.2 * beat, synth_felt_piano, pan_spread=0.35, vel=0.42, seed=bar * 4)
        # Cita del motivo SIA cada 2 compases
        if bar % 2 == 0:
            buf.add_mono(t0 + 0.5 * beat, synth_sia_chime(note_hz("F5"), 0.35, vel=0.34), pan=0.18)
            buf.add_mono(t0 + 1.0 * beat, synth_sia_chime(note_hz("A5"), 0.35, vel=0.36), pan=0.18)
            buf.add_mono(t0 + 1.5 * beat, synth_sia_chime(note_hz("C6"), 0.55, vel=0.40), pan=0.18)

    buf.apply_reverb(mix=0.24, decay=0.45, damping=0.50)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.30, hiss_level=0.0022, seed=605)
    out.normalize_peak(-2.0)
    meta = {
        "id": "sia_espera_bucle",
        "categoria": "institucion_sia",
        "titulo": "SIA · Melodía de espera institucional (bucle 16 s)",
        "bpm": 90,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Muzak corporativo retrofuturista en cinta tibia con cita recurrente del timbre SIA",
    }
    return out, meta


def build_utopia_firma() -> tuple[StereoBuffer, dict]:
    """Firma acústica de UTOPIA (24.0): simétrica, colectiva y exacta (mono, < 1.5 s)."""
    dur = 1.20
    buf = StereoBuffer(dur)
    # Cuatro pulsos equidistantes en quintas/octava (D4 - A4 - D5 - A4), sin tercera mayor comercial
    buf.add_mono(0.02, synth_relay_tick(vel=0.65, bright=2400.0, seed=701), pan=0.0)
    pulses = [(0.04, "D4", 0.16), (0.26, "A4", 0.16), (0.48, "D5", 0.16), (0.70, "A4", 0.32)]
    for t, n, d in pulses:
        buf.add_mono(t, synth_utopia_organ(note_hz(n), d, vel=0.80), pan=0.0)
    buf.add_mono(0.70, synth_utopia_organ(note_hz("D4"), 0.32, vel=0.45), pan=0.0)
    buf.add_mono(0.92, synth_relay_tick(vel=0.50, bright=1900.0, seed=702), pan=0.0)
    buf.apply_reverb(mix=0.08, decay=0.22, damping=0.60)
    buf.normalize_peak(-1.5)
    meta = {
        "id": "utopia_firma",
        "categoria": "institucion_utopia",
        "titulo": "UTOPIA · Firma acústica de asignación (24.0)",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Órgano seco simétrico en quintas justas (Re4-La4-Re5-La4) con sellos de teletipo",
    }
    return buf, meta


def build_utopia_espera_bucle() -> tuple[StereoBuffer, dict]:
    """Melodía de espera/coordinación de UTOPIA (90 BPM, 6 compases = 16.0 s bucle)."""
    loop_sec = 16.0
    beat = 60.0 / 90.0
    buf = StereoBuffer(loop_sec + 2.0)
    pattern = ["D4", "A4", "E4", "A4", "D4", "A4", "F4", "A4"]
    pedals = ["D3", "D3", "C3", "C3", "Bb2", "A2"]
    for bar, bass in enumerate(pedals):
        t0 = bar * 4.0 * beat
        buf.add_mono(t0, synth_utopia_organ(note_hz(bass), 3.6 * beat, vel=0.50), pan=-0.12)
        buf.add_mono(t0, synth_utopia_organ(note_hz("A3"), 3.6 * beat, vel=0.35), pan=0.12)
        for step, n in enumerate(pattern):
            ts = t0 + step * 0.5 * beat
            buf.add_mono(ts, synth_utopia_organ(note_hz(n), 0.28 * beat, vel=0.48 if step % 2 == 0 else 0.34), pan=0.08 if step % 2 else -0.08)
            if step % 2 == 0:
                buf.add_mono(ts, synth_relay_tick(vel=0.26, bright=2200.0, seed=bar * 8 + step), pan=0.0)

    buf.apply_reverb(mix=0.14, decay=0.34, damping=0.58)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.12, hiss_level=0.0010, seed=703)
    out.normalize_peak(-2.0)
    meta = {
        "id": "utopia_espera_bucle",
        "categoria": "institucion_utopia",
        "titulo": "UTOPIA · Ostinato de espera y orden colectivo (bucle 16 s)",
        "bpm": 90,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Ostinato geométrico en órgano seco, pedal en quinta y metrónomo mecánico regular",
    }
    return out, meta


def build_sintonia_barrido_son03() -> tuple[StereoBuffer, dict]:
    """SON-03: Barrido de dial físico del Medidor de campo (mono, < 1 s)."""
    dur = 0.78
    buf = StereoBuffer(dur)
    # Clic mecánico inicial + barrido heterodino analógico + estática de banda corta + encaje final
    buf.add_mono(0.01, synth_relay_tick(vel=0.75, bright=1700.0, seed=801), pan=0.0)

    n_sweep = int(0.56 * SR)
    sweep = [0.0] * n_sweep
    ph = 0.0
    for i in range(n_sweep):
        t = i / SR
        u = t / 0.56
        # Frecuencia desciende y cruza banda media como sintonizador analógico
        f = 1650.0 - 1150.0 * (u ** 0.75) + 45.0 * math.sin(2.0 * math.pi * 19.0 * t)
        ph += 2.0 * math.pi * f / SR
        env = math.sin(math.pi * u) ** 0.8
        sweep[i] = math.sin(ph) * env * 0.24
    buf.add_mono(0.08, sweep, pan=0.0)

    static_burst = synth_radio_static(0.54, amp=0.38, crackle=0.014, seed=802)
    for i in range(len(static_burst)):
        u = i / max(1, len(static_burst) - 1)
        static_burst[i] *= math.sin(math.pi * u)
    buf.add_mono(0.08, static_burst, pan=0.0)
    buf.add_mono(0.64, synth_relay_tick(vel=0.82, bright=2300.0, seed=803), pan=0.0)

    buf.normalize_peak(-1.5)
    meta = {
        "id": "sintonia_barrido_son03",
        "categoria": "sintonia",
        "titulo": "Sintonía · Barrido físico de dial (SON-03)",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 1,
        "instrumentacion": "Interruptor de baquelita, barrido heterodino analógico y estática de onda corta",
    }
    return buf, meta


def build_intro_llamada_boceto() -> tuple[StereoBuffer, dict]:
    """Boceto de 05-audio.md: La llamada de la intro (20.0 s)."""
    dur = 20.0
    buf = StereoBuffer(dur)
    # 0.0 - 2.2 s: estática de radio y sintonía hacia 88.0
    st = synth_radio_static(dur, amp=0.08, crackle=0.004, seed=901)
    for i in range(int(2.2 * SR)):
        st[i] *= 2.4 * (0.4 + 0.6 * math.sin(math.pi * i / (2.2 * SR)))
    buf.add_mono(0.0, st, pan=0.0)
    buf.add_mono(0.3, synth_relay_tick(vel=0.65, bright=1900.0, seed=902), pan=-0.1)

    # 2.0 s y 11.5 s: firma de SIA filtrada como retransmisión repetida
    for rep_t, deg in [(2.1, False), (11.6, True)]:
        buf.add_mono(rep_t, synth_sia_chime(note_hz("F4"), 0.26, vel=0.70, degraded=deg, seed=1), pan=0.05)
        buf.add_mono(rep_t + 0.22, synth_sia_chime(note_hz("A4"), 0.26, vel=0.72, degraded=deg, seed=2), pan=0.05)
        buf.add_mono(rep_t + 0.44, synth_sia_chime(note_hz("C5"), 0.45, vel=0.76, degraded=deg, seed=3), pan=0.05)

    # Colchón emocional del motivo «Última Señal» entrando tras la primera llamada
    buf.add_mono(3.2, synth_analog_pad(note_hz("D3"), 15.0, vel=0.40, cutoff=820.0, wow=0.0028), pan=-0.20)
    buf.add_mono(3.2, synth_warm_strings(note_hz("A3"), 14.8, vel=0.34, attack=1.4, release=1.8), pan=0.22)
    call_notes = [
        (4.2, "D4", 1.4), (5.6, "A4", 1.4), (7.0, "Bb4", 1.0), (8.0, "A4", 1.8),
        (13.2, "F4", 1.5), (14.7, "E4", 1.5), (16.2, "D4", 3.0),
    ]
    for t, n, d in call_notes:
        buf.add_mono(t, synth_felt_piano(note_hz(n), d, vel=0.68, seed=int(t * 7)), pan=-0.08)

    # Fundido suave de salida al final del boceto
    fade_n = int(1.4 * SR)
    for i in range(fade_n):
        idx = buf.n - fade_n + i
        g = 1.0 - (i / fade_n)
        buf.left[idx] *= g
        buf.right[idx] *= g

    buf.apply_reverb(mix=0.28, decay=0.55, damping=0.45)
    buf.apply_tape_character(warmth=0.26, hiss_level=0.0018, seed=903)
    buf.normalize_peak(-1.6)
    meta = {
        "id": "intro_llamada_boceto",
        "categoria": "boceto_escena",
        "titulo": "Boceto Intro · La llamada repetida (05-audio.md)",
        "bpm": 0,
        "duracion_s": dur,
        "bucle": False,
        "canales": 2,
        "instrumentacion": "Estática de onda corta, firma automática de SIA y motivo del Ingeniero en piano/pad",
    }
    return buf, meta


def build_contencion_ambiente_boceto() -> tuple[StereoBuffer, dict]:
    """Boceto de 05-audio.md: Ambiente de Contención (24.0 s bucle, sin timbre humano)."""
    loop_sec = 24.0
    buf = StereoBuffer(loop_sec + 4.0)

    # Zumbido grave de ventilación pesada y compuerta hidráulica
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=115.0, mod_hz=0.0833, amp=0.24, seed=951), pan=-0.25)
    buf.add_mono(0.0, synth_wind_texture(loop_sec, center_hz=155.0, mod_hz=0.125, amp=0.20, seed=952), pan=0.25)

    # Sub-dron en cuarta aumentada / quinta tensa (D2 + Ab2 muy tenue)
    buf.add_mono(0.0, synth_analog_pad(note_hz("D2"), 12.0, vel=0.38, cutoff=280.0, wow=0.0012), pan=-0.10)
    buf.add_mono(11.5, synth_analog_pad(note_hz("D2"), 12.5, vel=0.38, cutoff=300.0, wow=0.0012), pan=0.10)
    buf.add_mono(4.0, synth_analog_pad(note_hz("Ab2"), 8.0, vel=0.20, cutoff=340.0, wow=0.0020), pan=0.22)

    # Golpes lejanos de tubería/compuerta y goteos resonantes no humanos
    pipe_events = [2.4, 8.8, 15.2, 20.6]
    for idx, t in enumerate(pipe_events):
        pan = -0.38 if idx % 2 == 0 else 0.35
        buf.add_mono(t, synth_industrial_hit(58.0, metallic=0.65, vel=0.40, seed=960 + idx), pan=pan)

    # Pulso mecánico-biológico ambiguo (roce metálico / respiración de fuelle de compuerta, sin formantes vocales)
    rng = random.Random(970)
    for t_bellow in (3.0, 9.0, 15.0, 21.0):
        n_bel = int(2.6 * SR)
        bel = [0.0] * n_bel
        lp = 0.0
        for i in range(n_bel):
            u = i / n_bel
            env = math.sin(math.pi * u) ** 1.4
            w = rng.uniform(-1.0, 1.0)
            lp = lp * 0.91 + w * 0.09
            bel[i] = lp * env * 0.16
        buf.add_mono(t_bellow, bel, pan=0.12)

    buf.apply_reverb(mix=0.46, decay=0.70, damping=0.38)
    out = buf.fold_loop_tail(loop_sec)
    out.apply_tape_character(warmth=0.22, hiss_level=0.0016, seed=980)
    out.normalize_peak(-2.2)
    meta = {
        "id": "contencion_ambiente_boceto",
        "categoria": "boceto_escena",
        "titulo": "Boceto Contención · Compuerta y presencia ambigua (bucle 24 s)",
        "bpm": 0,
        "duracion_s": loop_sec,
        "bucle": True,
        "canales": 2,
        "instrumentacion": "Zumbido hidráulico, tubería metálica resonante y fuelle mecánico-biológico sin rasgos humanos",
    }
    return out, meta


def main() -> None:
    os.makedirs(MASTERS_DIR, exist_ok=True)
    builders = [
        build_dir_a_jrpg_acustico,
        build_dir_b_retrofuturismo_industrial,
        build_dir_c_ambiental_melancolico,
        build_tema_principal_p1_camara,
        build_tema_principal_p2_analogico,
        build_tema_principal_p3_sintesis,
        build_sia_firma_son02,
        build_sia_modulo_degradado,
        build_sia_espera_bucle,
        build_utopia_firma,
        build_utopia_espera_bucle,
        build_sintonia_barrido_son03,
        build_intro_llamada_boceto,
        build_contencion_ambiente_boceto,
    ]
    manifest = []
    for fn in builders:
        buf, meta = fn()
        wav_name = f"{meta['id']}.wav"
        wav_path = os.path.join(MASTERS_DIR, wav_name)
        is_mono = meta["canales"] == 1
        buf.save_wav(wav_path, mono=is_mono)
        meta["wav_maestro"] = f"assets/audio/aud_01/maestros/{wav_name}"
        meta["ogg_godot"] = f"assets/audio/aud_01/ogg/{meta['id']}.ogg"
        meta["herramienta"] = "Python 3.11.3 + matnichan_dsp.py (síntesis original local)"
        meta["licencia"] = "Original del proyecto (AUD-01 / MATNICHAN, libre de derechos de terceros)"
        manifest.append(meta)
        print(f"[OK] {wav_name} ({meta['duracion_s']:.2f}s, {'mono' if is_mono else 'estéreo'})")

    manifest_path = os.path.join(ROOT_DIR, "assets", "audio", "aud_01", "catalogo_fase1.json")
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    print(f"[OK] Manifiesto guardado en {manifest_path}")


if __name__ == "__main__":
    main()
