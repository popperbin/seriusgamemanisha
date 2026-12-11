"""Motor DSP modular y determinista para prototipos y maestros de MATNICHAN (AUD-01).

Genera audio PCM estéreo o mono a 44.1 kHz sin dependencias externas de Python,
con síntesis por tabla de ondas, modelado físico Karplus-Strong, filtros de dos polos,
saturación analógica de cinta, reverberación estéreo y envolventes de bucle sin saltos.
"""

from __future__ import annotations

import array
import math
import os
import random
import struct
import wave

SR = 44100
TWO_PI = 2.0 * math.pi
TBL_SIZE = 4096

# Tabla senoidal precalculada para síntesis rápida
_SIN_TBL = [math.sin(TWO_PI * i / TBL_SIZE) for i in range(TBL_SIZE)]


def midi_to_hz(midi: float) -> float:
    """Convierte una nota MIDI (puede ser fraccional) a frecuencia en Hz."""
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def note_hz(name: str) -> float:
    """Convierte notación científica ('D4', 'Bb3', 'F#5') a Hz."""
    semis = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    base = semis[name[0].upper()]
    idx = 1
    if len(name) > 2 and name[1] in ("#", "b"):
        base += 1 if name[1] == "#" else -1
        idx = 2
    octave = int(name[idx:])
    midi = (octave + 1) * 12 + base
    return midi_to_hz(midi)


class StereoBuffer:
    """Buffer de mezcla estéreo en coma flotante a 44.1 kHz."""

    def __init__(self, duration_sec: float, sr: int = SR) -> None:
        self.sr = sr
        self.n = int(round(duration_sec * sr))
        self.left = array.array("d", [0.0]) * self.n
        self.right = array.array("d", [0.0]) * self.n

    def add_mono(self, start_sec: float, samples: list[float] | array.array, pan: float = 0.0, gain: float = 1.0) -> None:
        """Mezcla una señal mono en el buffer usando ley de panoramización de potencia constante."""
        start_idx = int(round(start_sec * self.sr))
        theta = (max(-1.0, min(1.0, pan)) + 1.0) * (math.pi * 0.25)
        gl = math.cos(theta) * gain
        gr = math.sin(theta) * gain
        left = self.left
        right = self.right
        n_buf = self.n
        for i, val in enumerate(samples):
            pos = start_idx + i
            if 0 <= pos < n_buf:
                left[pos] += val * gl
                right[pos] += val * gr

    def add_stereo(self, start_sec: float, l_samples: array.array, r_samples: array.array, gain: float = 1.0) -> None:
        """Mezcla una señal estéreo en el buffer."""
        start_idx = int(round(start_sec * self.sr))
        left = self.left
        right = self.right
        n_buf = self.n
        for i in range(len(l_samples)):
            pos = start_idx + i
            if 0 <= pos < n_buf:
                left[pos] += l_samples[i] * gain
                right[pos] += r_samples[i] * gain

    def fold_loop_tail(self, loop_sec: float) -> "StereoBuffer":
        """Envuelve el exceso posterior a loop_sec sobre el inicio para bucles sin saltos."""
        loop_n = int(round(loop_sec * self.sr))
        out = StereoBuffer(loop_sec, self.sr)
        for i in range(loop_n):
            out.left[i] = self.left[i]
            out.right[i] = self.right[i]
        tail_n = min(self.n - loop_n, loop_n)
        for i in range(tail_n):
            out.left[i] += self.left[loop_n + i]
            out.right[i] += self.right[loop_n + i]
        return out

    def apply_reverb(self, mix: float = 0.25, decay: float = 0.55, damping: float = 0.45) -> None:
        """Aplica reverberación estéreo tipo Schroeder con difusión cruzada."""
        if mix <= 0.0:
            return
        delays_l = [1557, 1617, 1491, 1422]
        delays_r = [1580, 1640, 1514, 1445]
        ap_delays = [225, 556]

        n = self.n
        left = self.left
        right = self.right
        wet_l = array.array("d", [0.0]) * n
        wet_r = array.array("d", [0.0]) * n

        def run_comb(src: array.array, dst: array.array, dly: int, fb: float, damp: float) -> None:
            buf = [0.0] * dly
            idx = 0
            filt = 0.0
            one_minus = 1.0 - damp
            for i in range(n):
                y = buf[idx]
                filt = y * one_minus + filt * damp
                buf[idx] = src[i] + filt * fb
                dst[i] += y * 0.25
                idx += 1
                if idx >= dly:
                    idx = 0

        for d in delays_l:
            run_comb(left, wet_l, d, decay, damping)
        for d in delays_r:
            run_comb(right, wet_r, d, decay, damping)

        # Allpass en serie para suavizar densidad de ecos
        for dly in ap_delays:
            for wet in (wet_l, wet_r):
                buf = [0.0] * dly
                idx = 0
                for i in range(n):
                    x = wet[i]
                    b = buf[idx]
                    y = -x + b
                    buf[idx] = x + b * 0.5
                    wet[i] = y
                    idx += 1
                    if idx >= dly:
                        idx = 0

        dry = 1.0 - mix * 0.35
        for i in range(n):
            wl = wet_l[i] * 0.85 + wet_r[i] * 0.15
            wr = wet_r[i] * 0.85 + wet_l[i] * 0.15
            left[i] = left[i] * dry + wl * mix
            right[i] = right[i] * dry + wr * mix

    def apply_tape_character(self, warmth: float = 0.25, hiss_level: float = 0.0018, seed: int = 101) -> None:
        """Añade saturación suave de cinta, deriva sutil y suelo de ruido cálido filtrado."""
        rng = random.Random(seed)
        lp_l = 0.0
        lp_r = 0.0
        hiss_lp = 0.0
        left = self.left
        right = self.right
        for i in range(self.n):
            # Ruido rosa aproximado de bajo nivel
            w = rng.uniform(-1.0, 1.0)
            hiss_lp = hiss_lp * 0.86 + w * 0.14
            xl = left[i] + hiss_lp * hiss_level
            xr = right[i] + hiss_lp * hiss_level * 0.92
            # Saturación suave cúbica / tanh
            if warmth > 0.0:
                xl = math.tanh(xl * (1.0 + warmth)) / (1.0 + warmth * 0.45)
                xr = math.tanh(xr * (1.0 + warmth)) / (1.0 + warmth * 0.45)
            # Suavizado sutil de agudos extremos
            lp_l = lp_l * 0.12 + xl * 0.88
            lp_r = lp_r * 0.12 + xr * 0.88
            left[i] = lp_l
            right[i] = lp_r

    def normalize_peak(self, target_db: float = -1.5) -> float:
        """Normaliza por pico sin alterar la dinámica relativa; devuelve la ganancia aplicada."""
        peak = 0.0
        for i in range(self.n):
            al = abs(self.left[i])
            ar = abs(self.right[i])
            if al > peak:
                peak = al
            if ar > peak:
                peak = ar
        if peak < 1e-9:
            return 1.0
        target_amp = 10.0 ** (target_db / 20.0)
        gain = target_amp / peak
        for i in range(self.n):
            self.left[i] *= gain
            self.right[i] *= gain
        return gain

    def save_wav(self, path: str, mono: bool = False) -> None:
        """Exporta el buffer a WAV PCM 16-bit a 44.1 kHz."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with wave.open(path, "wb") as wf:
            wf.setnchannels(1 if mono else 2)
            wf.setsampwidth(2)
            wf.setframerate(self.sr)
            if mono:
                pcm = array.array("h")
                for i in range(self.n):
                    val = 0.5 * (self.left[i] + self.right[i])
                    s = int(max(-32767, min(32767, round(val * 32767.0))))
                    pcm.append(s)
                wf.writeframes(pcm.tobytes())
            else:
                pcm = array.array("h")
                for i in range(self.n):
                    sl = int(max(-32767, min(32767, round(self.left[i] * 32767.0))))
                    sr_val = int(max(-32767, min(32767, round(self.right[i] * 32767.0))))
                    pcm.append(sl)
                    pcm.append(sr_val)
                wf.writeframes(pcm.tobytes())


def _biquad_lowpass(samples: list[float], cutoff_hz: float, q: float = 0.707, sr: int = SR) -> list[float]:
    """Filtro pasa-bajos Butterworth/resonante de dos polos."""
    w0 = TWO_PI * min(cutoff_hz, sr * 0.45) / sr
    cos_w = math.cos(w0)
    alpha = math.sin(w0) / (2.0 * q)
    b0 = (1.0 - cos_w) * 0.5
    b1 = 1.0 - cos_w
    b2 = b0
    a0 = 1.0 + alpha
    a1 = -2.0 * cos_w
    a2 = 1.0 - alpha

    b0 /= a0
    b1 /= a0
    b2 /= a0
    a1 /= a0
    a2 /= a0

    x1 = x2 = y1 = y2 = 0.0
    out = [0.0] * len(samples)
    for i, x0 in enumerate(samples):
        y0 = b0 * x0 + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1 = x1, x0
        y2, y1 = y1, y0
        out[i] = y0
    return out


def _biquad_bandpass(samples: list[float], center_hz: float, q: float = 1.5, sr: int = SR) -> list[float]:
    """Filtro pasa-banda de dos polos."""
    w0 = TWO_PI * min(center_hz, sr * 0.45) / sr
    cos_w = math.cos(w0)
    alpha = math.sin(w0) / (2.0 * q)
    b0 = alpha
    b1 = 0.0
    b2 = -alpha
    a0 = 1.0 + alpha
    a1 = -2.0 * cos_w
    a2 = 1.0 - alpha

    b0 /= a0
    b1 /= a0
    b2 /= a0
    a1 /= a0
    a2 /= a0

    x1 = x2 = y1 = y2 = 0.0
    out = [0.0] * len(samples)
    for i, x0 in enumerate(samples):
        y0 = b0 * x0 + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1 = x1, x0
        y2, y1 = y1, y0
        out[i] = y0
    return out


def synth_felt_piano(freq: float, dur: float, vel: float = 0.8, seed: int = 1) -> list[float]:
    """Piano íntimo con fieltro: armónicos cálidos con caída natural y golpe suave de macillo."""
    rel = 0.55
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    rng = random.Random(seed + int(freq * 10))
    out = [0.0] * total_n

    # Par de cuerdas levemente desafinadas + armónicos con decaimiento proporcional
    partials = [
        (1.000, 1.00, 1.35),
        (1.0014, 0.55, 1.45),
        (2.001, 0.34, 2.40),
        (3.003, 0.14, 3.80),
        (4.006, 0.05, 5.50),
    ]
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    phases = [rng.random() * TBL_SIZE for _ in partials]
    incs = [freq * mult * TBL_SIZE / SR for mult, _, _ in partials]
    att_n = max(1, int(0.009 * SR))

    for i in range(total_n):
        t = i / SR
        env_main = (i / att_n) if i < att_n else 1.0
        if i >= dur_n:
            env_main *= math.exp(-(i - dur_n) / (0.14 * SR))
        val = 0.0
        for p_idx, (_, amp, rate) in enumerate(partials):
            ph = phases[p_idx]
            val += tbl[int(ph) & mask] * amp * math.exp(-t * rate)
            phases[p_idx] = ph + incs[p_idx]
        # Transitorio de fieltro en los primeros 18 ms
        if i < int(0.018 * SR):
            hammer = rng.uniform(-1.0, 1.0) * math.exp(-t * 190.0) * 0.16
            val += hammer
        out[i] = val * env_main * vel * 0.42

    return _biquad_lowpass(out, min(2600.0, freq * 6.5), q=0.65)


def synth_plucked_string(freq: float, dur: float, vel: float = 0.75, brightness: float = 0.45, seed: int = 7) -> list[float]:
    """Cuerda pulsada mediante síntesis física Karplus-Strong con bucle amortiguado."""
    rel = 0.35
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    delay_len = max(8, int(round(SR / freq)))
    rng = random.Random(seed + delay_len)

    # Excitación filtrada suave (pulso con dedos, no púa metálica)
    ring = [rng.uniform(-1.0, 1.0) for _ in range(delay_len)]
    ring = _biquad_lowpass(ring, min(3200.0, freq * 7.0), q=0.7)
    prev = 0.0
    for j in range(delay_len):
        ring[j] = ring[j] * 0.65 + prev * 0.35
        prev = ring[j]

    out = [0.0] * total_n
    idx = 0
    damp = 0.9965 - (1.0 - brightness) * 0.0025
    lp_coef = 0.32 + brightness * 0.35
    last = 0.0
    for i in range(total_n):
        cur = ring[idx]
        nxt = ring[(idx + 1) % delay_len]
        filtered = (cur * lp_coef + nxt * (1.0 - lp_coef)) * damp
        ring[idx] = filtered
        idx = (idx + 1) % delay_len
        env = 1.0 if i < dur_n else math.exp(-(i - dur_n) / (0.10 * SR))
        if i < 40:
            env *= i / 40.0
        out[i] = cur * env * vel * 0.55
    return out


def synth_warm_strings(freq: float, dur: float, vel: float = 0.65, attack: float = 0.35, release: float = 0.65) -> list[float]:
    """Sección de cuerdas cálidas con vibrato retrasado y desafinación coral."""
    total_n = int((dur + release) * SR)
    dur_n = int(dur * SR)
    att_n = max(1, int(attack * SR))
    rel_n = max(1, int(release * SR))
    voices = [(-0.0032, 0.34), (-0.0011, 0.45), (0.0012, 0.45), (0.0035, 0.32)]
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    phases = [0.0, 700.0, 1500.0, 2300.0]
    out = [0.0] * total_n

    for i in range(total_n):
        t = i / SR
        if i < att_n:
            env = 0.5 - 0.5 * math.cos(math.pi * i / att_n)
        elif i < dur_n:
            env = 1.0
        else:
            k = min(1.0, (i - dur_n) / rel_n)
            env = 0.5 + 0.5 * math.cos(math.pi * k)

        vib_amt = max(0.0, min(1.0, (t - 0.25) * 1.5)) * 0.0035
        vib = 1.0 + vib_amt * math.sin(TWO_PI * 4.8 * t)

        acc = 0.0
        for v_idx, (det, amp) in enumerate(voices):
            f_inst = freq * (1.0 + det) * vib
            phases[v_idx] += f_inst * TBL_SIZE / SR
            ph = phases[v_idx]
            s1 = tbl[int(ph) & mask]
            s2 = tbl[int(ph * 2.0) & mask] * 0.36
            s3 = tbl[int(ph * 3.0) & mask] * 0.14
            acc += (s1 + s2 + s3) * amp
        out[i] = acc * env * vel * 0.26

    return _biquad_lowpass(out, min(2800.0, freq * 5.0), q=0.6)


def synth_woodwind(freq: float, dur: float, vel: float = 0.7) -> list[float]:
    """Viento madera melancólico (tipo flauta baja / clarinete de cámara) con aire sutil."""
    rel = 0.22
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    att_n = max(1, int(0.08 * SR))
    rel_n = max(1, int(rel * SR))
    rng = random.Random(int(freq * 13))
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    ph = 0.0
    breath_lp = 0.0
    out = [0.0] * total_n

    for i in range(total_n):
        t = i / SR
        if i < att_n:
            env = math.sin(math.pi * 0.5 * i / att_n)
        elif i < dur_n:
            env = 1.0 - 0.08 * ((i - att_n) / max(1, dur_n - att_n))
        else:
            env = max(0.0, 1.0 - (i - dur_n) / rel_n) ** 1.5
        vib = 1.0 + max(0.0, min(1.0, (t - 0.18) * 2.0)) * 0.0045 * math.sin(TWO_PI * 5.1 * t)
        ph += freq * vib * TBL_SIZE / SR
        tone = (
            tbl[int(ph) & mask] * 0.78
            + tbl[int(ph * 2.0) & mask] * 0.18
            + tbl[int(ph * 3.0) & mask] * 0.14
        )
        breath = rng.uniform(-1.0, 1.0)
        breath_lp = breath_lp * 0.82 + breath * 0.18
        breath_env = 0.12 * math.exp(-t * 9.0) + 0.03
        out[i] = (tone + breath_lp * breath_env) * env * vel * 0.45

    return _biquad_lowpass(out, min(3000.0, freq * 4.5), q=0.7)


def synth_analog_pad(freq: float, dur: float, vel: float = 0.65, cutoff: float = 1100.0, wow: float = 0.0028) -> list[float]:
    """Polisinte analógico de cinta con deriva lenta y filtro cálido."""
    rel = 0.6
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    att_n = max(1, int(0.30 * SR))
    rel_n = max(1, int(rel * SR))
    out = [0.0] * total_n
    ph1 = 0.0
    ph2 = 0.37

    for i in range(total_n):
        t = i / SR
        if i < att_n:
            env = 0.5 - 0.5 * math.cos(math.pi * i / att_n)
        elif i < dur_n:
            env = 1.0
        else:
            k = min(1.0, (i - dur_n) / rel_n)
            env = 0.5 + 0.5 * math.cos(math.pi * k)

        drift = 1.0 + wow * math.sin(TWO_PI * 0.42 * t) + wow * 0.4 * math.sin(TWO_PI * 3.7 * t)
        f1 = freq * 0.997 * drift
        f2 = freq * 1.003 * drift
        ph1 = (ph1 + f1 / SR) % 1.0
        ph2 = (ph2 + f2 / SR) % 1.0
        # Diente de sierra suave limitado en banda (suma parcial rápida) + sub-triángulo
        saw1 = (2.0 * ph1 - 1.0) * 0.5 + (2.0 * ((ph1 * 2.0) % 1.0) - 1.0) * 0.15
        saw2 = (2.0 * ph2 - 1.0) * 0.5
        tri = 1.0 - 4.0 * abs(ph1 - 0.5)
        out[i] = (saw1 * 0.42 + saw2 * 0.42 + tri * 0.35) * env * vel * 0.36

    return _biquad_lowpass(out, cutoff, q=0.85)


def synth_analog_lead(freq: float, dur: float, vel: float = 0.75, cutoff: float = 1900.0) -> list[float]:
    """Sintetizador melódico analógico cálido con ligero deslizamiento y modulación de cinta."""
    rel = 0.28
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    att_n = max(1, int(0.03 * SR))
    rel_n = max(1, int(rel * SR))
    out = [0.0] * total_n
    ph1 = 0.0
    ph2 = 0.25

    for i in range(total_n):
        t = i / SR
        if i < att_n:
            env = i / att_n
        elif i < dur_n:
            env = 0.72 + 0.28 * math.exp(-t * 3.5)
        else:
            env = max(0.0, (1.0 - (i - dur_n) / rel_n) ** 1.5) * 0.72

        drift = 1.0 + 0.0022 * math.sin(TWO_PI * 4.5 * t) * min(1.0, t * 2.5) + 0.0014 * math.sin(TWO_PI * 0.5 * t)
        ph1 = (ph1 + freq * 0.9985 * drift / SR) % 1.0
        ph2 = (ph2 + freq * 1.0015 * drift / SR) % 1.0
        # Pulso cálido 38% + triángulo
        p1 = 0.65 if ph1 < 0.38 else -0.65
        tri = 1.0 - 4.0 * abs(ph2 - 0.5)
        out[i] = (p1 * 0.48 + tri * 0.52) * env * vel * 0.38

    return _biquad_lowpass(out, cutoff, q=0.95)


def synth_tube_bass(freq: float, dur: float, vel: float = 0.8) -> list[float]:
    """Bajo cálido de válvula con saturación armónica suave y cuerpo grave."""
    rel = 0.20
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    att_n = max(1, int(0.015 * SR))
    rel_n = max(1, int(rel * SR))
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    ph = 0.0
    out = [0.0] * total_n

    for i in range(total_n):
        t = i / SR
        env = (i / att_n) if i < att_n else (1.0 if i < dur_n else max(0.0, 1.0 - (i - dur_n) / rel_n))
        env *= 0.65 + 0.35 * math.exp(-t * 4.0)
        ph += freq * TBL_SIZE / SR
        raw = tbl[int(ph) & mask] * 0.85 + tbl[int(ph * 2.0) & mask] * 0.30 + tbl[int(ph * 3.0) & mask] * 0.12
        out[i] = math.tanh(raw * 1.45) * env * vel * 0.48

    return _biquad_lowpass(out, min(950.0, freq * 5.5), q=0.7)


def synth_sia_chime(freq: float, dur: float, vel: float = 0.85, degraded: bool = False, seed: int = 11) -> list[float]:
    """Campana eléctrica cálida de anuncio SIA; opción degradada con caída de cinta y altavoz."""
    rel = 0.42
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    ph = 0.0
    rng = random.Random(seed)
    out = [0.0] * total_n

    for i in range(total_n):
        t = i / SR
        att = min(1.0, i / (0.008 * SR))
        env = att * math.exp(-t * 3.2)
        if i >= dur_n:
            env *= math.exp(-(i - dur_n) / (0.14 * SR))
        pitch_sag = 1.0
        if degraded:
            pitch_sag = 1.0 - 0.022 * min(1.0, t * 1.4) + 0.004 * math.sin(TWO_PI * 5.5 * t)
        ph += freq * pitch_sag * TBL_SIZE / SR
        tone = (
            tbl[int(ph) & mask] * 0.78
            + tbl[int(ph * 2.0) & mask] * 0.28 * math.exp(-t * 4.5)
            + tbl[int(ph * 3.0) & mask] * 0.12 * math.exp(-t * 8.0)
            + tbl[int(ph * 4.08) & mask] * 0.05 * math.exp(-t * 14.0)
        )
        if degraded and rng.random() < 0.015:
            tone += rng.uniform(-0.18, 0.18)
        out[i] = tone * env * vel * 0.55

    if degraded:
        return _biquad_bandpass(out, 1150.0, q=0.9)
    return _biquad_lowpass(out, 4200.0, q=0.65)


def synth_utopia_organ(freq: float, dur: float, vel: float = 0.8) -> list[float]:
    """Órgano seco geométrico de UTOPIA: armónicos pares/impares limpios, ataque exacto."""
    rel = 0.10
    total_n = int((dur + rel) * SR)
    dur_n = int(dur * SR)
    att_n = max(1, int(0.012 * SR))
    rel_n = max(1, int(rel * SR))
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    ph = 0.0
    out = [0.0] * total_n

    for i in range(total_n):
        env = (i / att_n) if i < att_n else (1.0 if i < dur_n else max(0.0, 1.0 - (i - dur_n) / rel_n))
        ph += freq * TBL_SIZE / SR
        tone = (
            tbl[int(ph) & mask] * 0.65
            + tbl[int(ph * 2.0) & mask] * 0.32
            + tbl[int(ph * 3.0) & mask] * 0.18
            + tbl[int(ph * 4.0) & mask] * 0.10
            + tbl[int(ph * 6.0) & mask] * 0.04
        )
        out[i] = tone * env * vel * 0.44

    return _biquad_lowpass(out, 2600.0, q=0.7)


def synth_relay_tick(vel: float = 0.5, bright: float = 1800.0, seed: int = 3) -> list[float]:
    """Chasquido breve de relé mecánico o teletipo."""
    n = int(0.045 * SR)
    rng = random.Random(seed)
    raw = [rng.uniform(-1.0, 1.0) * math.exp(-(i / SR) * 160.0) for i in range(n)]
    bp = _biquad_bandpass(raw, bright, q=2.2)
    return [x * vel * 0.7 for x in bp]


def synth_industrial_hit(freq: float = 85.0, metallic: float = 0.45, vel: float = 0.65, seed: int = 5) -> list[float]:
    """Golpe mecánico grave con resonancia metálica amortiguada."""
    n = int(0.32 * SR)
    rng = random.Random(seed)
    out = [0.0] * n
    ph = 0.0
    ph_m1 = 0.0
    ph_m2 = 0.0
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    for i in range(n):
        t = i / SR
        f_body = freq * (1.0 + 1.6 * math.exp(-t * 45.0))
        ph += f_body * TBL_SIZE / SR
        ph_m1 += (freq * 3.71) * TBL_SIZE / SR
        ph_m2 += (freq * 5.83) * TBL_SIZE / SR
        body = tbl[int(ph) & mask] * math.exp(-t * 14.0)
        metal = (tbl[int(ph_m1) & mask] * 0.6 + tbl[int(ph_m2) & mask] * 0.4) * math.exp(-t * 22.0) * metallic
        noise = rng.uniform(-1.0, 1.0) * math.exp(-t * 95.0) * 0.25
        out[i] = (body + metal + noise) * vel * 0.55
    return _biquad_lowpass(out, 2400.0, q=0.7)


def synth_wind_texture(dur: float, center_hz: float = 380.0, mod_hz: float = 0.125, amp: float = 0.16, seed: int = 21) -> list[float]:
    """Viento de ladera húmeda / corriente de túnel con modulación periódica compatible con bucle."""
    n = int(round(dur * SR))
    fade_n = min(n // 4, int(1.5 * SR))
    rng = random.Random(seed)
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n + fade_n)]
    bp = _biquad_bandpass(raw, center_hz, q=1.4)
    bp2 = _biquad_lowpass(raw, 130.0, q=0.7)
    # Solapa la cola extra [n : n+fade_n] sobre [0 : fade_n] tras filtrar para continuidad exacta
    mixed = [0.0] * n
    for i in range(n):
        mixed[i] = bp[i] * 0.75 + bp2[i] * 0.45
    for i in range(fade_n):
        a = i / fade_n
        tail_val = bp[n + i] * 0.75 + bp2[n + i] * 0.45
        mixed[i] = mixed[i] * a + tail_val * (1.0 - a)
    out = [0.0] * n
    cycles = max(1, int(round(dur * mod_hz)))
    exact_mod = cycles / dur
    for i in range(n):
        t = i / SR
        swirl = 0.65 + 0.35 * math.sin(TWO_PI * exact_mod * t)
        out[i] = mixed[i] * swirl * amp
    return out


def synth_radio_static(dur: float, amp: float = 0.22, crackle: float = 0.008, seed: int = 42) -> list[float]:
    """Estática de onda corta analógica con chasquidos suaves."""
    n = int(round(dur * SR))
    rng = random.Random(seed)
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    bp = _biquad_bandpass(raw, 1450.0, q=0.85)
    out = [0.0] * n
    for i in range(n):
        pop = rng.uniform(-1.0, 1.0) * 1.8 if rng.random() < crackle else 0.0
        out[i] = (bp[i] * 0.8 + pop * 0.2) * amp
    return _biquad_lowpass(out, 3600.0, q=0.7)


def synth_water_drip(freq: float = 1150.0, vel: float = 0.4, seed: int = 55) -> list[float]:
    """Gota de agua resonante en cueva/hormigón con barrido ascendente rápido."""
    n = int(0.18 * SR)
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    ph = 0.0
    out = [0.0] * n
    for i in range(n):
        t = i / SR
        f_inst = freq * (1.0 + 0.55 * (1.0 - math.exp(-t * 42.0)))
        ph += f_inst * TBL_SIZE / SR
        env = min(1.0, i / (0.004 * SR)) * math.exp(-t * 28.0)
        out[i] = tbl[int(ph) & mask] * env * vel * 0.45
    return out


def synth_paper_rustle(dur: float = 0.26, vel: float = 0.65, seed: int = 77) -> list[float]:
    """Roce de papel de archivo / folio con envolvente en dos pliegues."""
    n = int(dur * SR)
    rng = random.Random(seed)
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    bp1 = _biquad_bandpass(raw, 2400.0, q=1.2)
    bp2 = _biquad_bandpass(raw, 4200.0, q=1.6)
    out = [0.0] * n
    for i in range(n):
        u = i / max(1, n - 1)
        env = math.sin(math.pi * u) ** 1.3 * (0.65 + 0.35 * math.sin(TWO_PI * 3.5 * u))
        out[i] = (bp1[i] * 0.65 + bp2[i] * 0.35) * env * vel * 0.85
    return out


def synth_brass_ring_drop(base_freq: float = 540.0, vel: float = 0.78, seed: int = 88) -> list[float]:
    """Impacto y rebote de aro/abrazadera metálica sobre hormigón (aro_suelo)."""
    n = int(0.48 * SR)
    rng = random.Random(seed)
    modes = [(1.0, 1.0, 9.5), (1.58, 0.72, 12.0), (2.41, 0.48, 16.0), (3.19, 0.30, 21.0), (4.62, 0.16, 28.0)]
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    out = [0.0] * n
    bounces = [(0.0, 1.0), (0.115, 0.44), (0.205, 0.19)]
    for b_t, b_amp in bounces:
        b_idx = int(b_t * SR)
        phases = [0.0] * len(modes)
        for i in range(b_idx, n):
            t = (i - b_idx) / SR
            acc = rng.uniform(-1.0, 1.0) * math.exp(-t * 140.0) * 0.35
            for m_idx, (mult, amp, decay) in enumerate(modes):
                phases[m_idx] += base_freq * mult * TBL_SIZE / SR
                acc += tbl[int(phases[m_idx]) & mask] * amp * math.exp(-t * decay)
            out[i] += acc * b_amp * vel * 0.42
    return _biquad_lowpass(out, 4600.0, q=0.7)


def synth_footstep(surface: str = "earth", variant: int = 0, vel: float = 0.65) -> list[float]:
    """Pisada breve para sincronizar con el ciclo de marcha del Cartógrafo (0 / 375 ms)."""
    n = int(0.16 * SR)
    rng = random.Random(900 + variant * 37 + (0 if surface == "earth" else 100))
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    if surface == "earth":
        grit = _biquad_bandpass(raw, 1100.0 + variant * 140.0, q=1.1)
        thud_f = 95.0 + variant * 8.0
        decay_t = 34.0
        decay_g = 24.0
    else:
        grit = _biquad_bandpass(raw, 1850.0 + variant * 190.0, q=1.6)
        thud_f = 135.0 + variant * 10.0
        decay_t = 44.0
        decay_g = 38.0
    tbl = _SIN_TBL
    mask = TBL_SIZE - 1
    ph = 0.0
    out = [0.0] * n
    for i in range(n):
        t = i / SR
        ph += thud_f * (1.0 + 0.8 * math.exp(-t * 60.0)) * TBL_SIZE / SR
        thud = tbl[int(ph) & mask] * math.exp(-t * decay_t)
        grain = grit[i] * math.exp(-t * decay_g) * (0.7 + 0.3 * math.sin(TWO_PI * 38.0 * t))
        att = min(1.0, i / (0.004 * SR))
        out[i] = (thud * 0.55 + grain * 0.65) * att * vel * 0.72
    return _biquad_lowpass(out, 3200.0, q=0.7)

