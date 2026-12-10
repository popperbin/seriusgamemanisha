"""ART-COR-02 · Almacén SIA en pixel art JRPG 3/4 (Chrono Trigger como patrón de construcción, no como fuente).

Cómo trabaja: todo se pinta por *material + nivel de luz* (rampas de 6 tonos derivadas del manual §3) y se cuantiza
con tramado ordenado, como los degradados de SNES. El almacén se pinta entero a 320×192 respetando la cuadrícula de
16 px y luego se corta en mosaicos únicos (atlas reutilizable). Objetos y personajes salen como sprites sueltos.
Godot (escaparate/calibracion_cor02) monta TileMapLayer, sprites con orden de profundidad, luces y partículas desde
assets/cor02/almacen.json. Todo es original; no contiene material de terceros.

Uso: python tools/arte/cor02.py            → assets/cor02/*  y  docs/referencias-visuales/art-cor-02/*
     python tools/arte/cor02.py --comparar → además compone la comparación con las capturas de Godot
"""
import json
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "assets" / "cor02"
DOC = RAIZ / "docs" / "referencias-visuales" / "art-cor-02"
T, MW, MH = 16, 20, 12
ANCHO, ALTO, VISIBLE = MW * T, MH * T, 180


def hx(s):
    return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.uint8)


# 0 contorno · 1 sombra profunda · 2 sombra · 3 base · 4 luz · 5 brillo. Base = color del manual cuando existe;
# las sombras derivan hacia azul-violeta y las luces hacia arena (rampas con desplazamiento de tono, como en SNES).
RAMPAS = {k: [hx(c) for c in v.split()] for k, v in {
    "hormigon": "#1b1f20 #353a37 #575a52 #85867A #a5a08a #c6bd9e",
    "acero": "#151a1e #29323a #45524f #697A73 #8d9e92 #b6c4b2",
    "hierro": "#0e1013 #1d2125 #2f3438 #41464A #60676b #878d8d",
    "cobre": "#24140f #4e2a1e #7a4630 #A66A45 #c98d62 #e9bc8c",
    "laton": "#231c10 #4d3f22 #7a6638 #A68B50 #cbb06e #ecdca0",
    "oxido": "#21130f #45271c #6e4632 #956449 #b5845e #d1a87c",
    "sia": "#101712 #1c2720 #29362C #526B42 #6b8756 #91ab74",
    "crema": "#4f4a3e #857c66 #b0a68b #D6CBB0 #EAE7DA #F0EBDD",
    "carton": "#21170f #45301f #6e4e33 #94704c #b8946a #d8bb8e",
    "piel": "#2b1a17 #5c392d #8a5e47 #b8865e #d9a97f #f0caa2",
    "pelo": "#0d0b0b #1d1714 #2f2520 #463730 #5f4a3c #7a604c",
    "tela": "#0f1318 #1b222a #2a343f #3e4c59 #566a77 #77909e",
    "rojo": "#1e0c0c #47191a #73302a #B7493D #d1715c #ea9b80",
    "ambar": "#36230c #74501f #ad7d33 #D7A34D #f2cf86 #fff2c8",
    "terminal": "#13200f #2b4527 #4e7443 #A1BF82 #d3e8b8 #f4fbe6",
    "azul": "#0e171b #1f343d #3b5d69 #6797A4 #9cc4cc #d4eef0",
    "carne": "#1f1014 #432328 #6d3f3d #956558 #b98a75 #d9b096",
    "hueso": "#3a3226 #675b45 #958668 #c2b592 #DDD4B8 #f4eed9",
    "musgo": "#10160d #1f2b19 #334626 #4f6a35 #6f8f44 #95b45c",
    "oliva": "#1a1e13 #2e3421 #485033 #646E48 #7f8b5a #a1ad78",
}.items()}
MATS = list(RAMPAS)
MI = {m: i for i, m in enumerate(MATS)}
PAL = np.array([RAMPAS[m] for m in MATS], np.uint8)
K = hx("#171D1A")
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + 0.5) / 16
MOTEADO = np.random.default_rng(7).random((64, 64))  # umbral aleatorio periódico: moteado de SNES sin damero


def ruido(w, h, celda, semilla):
    """Ruido de valor periódico (w y h múltiplos de celda): las texturas casan al repetirse."""
    g = np.random.default_rng(semilla).random((h // celda, w // celda))
    gh, gw = g.shape
    y, x = np.arange(h) / celda, np.arange(w) / celda
    y0, x0 = np.floor(y).astype(int), np.floor(x).astype(int)
    fy, fx = y - y0, x - x0
    fy, fx = (fy * fy * (3 - 2 * fy))[:, None], (fx * fx * (3 - 2 * fx))[None, :]
    a, b = g[np.ix_(y0 % gh, x0 % gw)], g[np.ix_(y0 % gh, (x0 + 1) % gw)]
    c, d = g[np.ix_((y0 + 1) % gh, x0 % gw)], g[np.ix_((y0 + 1) % gh, (x0 + 1) % gw)]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


class Lamina:
    """Lienzo de material (M, −1 vacío, −2 color fijo) y nivel de luz (V)."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.M = np.full((h, w), -1)
        self.V = np.zeros((h, w))
        self.fijo = {}
        self.ys, self.xs = np.mgrid[0:h, 0:w]

    def pinta(self, sel, mat, v):
        self.M[sel] = MI[mat]
        self.V[sel] = v[sel] if isinstance(v, np.ndarray) and v.shape == self.M.shape else v

    def px(self, x, y, mat, v):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.M[y, x], self.V[y, x] = MI[mat], v

    def fija(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.M[y, x] = -2
            self.fijo[(x, y)] = hx(c)

    def rect(self, x0, y0, x1, y1):
        return (self.xs >= x0) & (self.xs <= x1) & (self.ys >= y0) & (self.ys <= y1)

    def elipse(self, cx, cy, rx, ry):
        return ((self.xs + .5 - cx) / rx) ** 2 + ((self.ys + .5 - cy) / ry) ** 2 <= 1

    def linea(self, x0, y0, x1, y1, mat, v, grosor=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n):
            t = i / max(n - 1, 1)
            x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
            for g in range(grosor):
                self.px(x + g, y, mat, v)

    def sombrear(self, luz=.8, sombra=.9, oclusion=.6):
        """Sombreado de vecinos para siluetas dibujadas a mano: luz arriba-izquierda, sombra abajo-derecha."""
        M0, V = self.M.copy(), self.V
        for y, x in zip(*np.nonzero(M0 >= 0)):
            def vacio(nx, ny):
                return not (0 <= nx < self.w and 0 <= ny < self.h) or M0[ny, nx] == -1
            if vacio(x, y - 1) or vacio(x - 1, y):
                V[y, x] += luz
            if vacio(x, y + 1) or vacio(x + 1, y):
                V[y, x] -= sombra
            if y > 0 and M0[y - 1, x] not in (-1, M0[y, x]):
                V[y, x] -= oclusion
        return self

    def imagen(self, contorno=True, tramado=.5, moteado=False):
        umbral = MOTEADO[self.ys % 64, self.xs % 64] if moteado else BAYER[self.ys % 4, self.xs % 4]
        b = .5 + (umbral - .5) * tramado
        fl = np.floor(self.V)
        i = np.clip(fl + ((self.V - fl) > b), 0, 5).astype(int)
        out = np.zeros((self.h, self.w, 4), np.uint8)
        ok = self.M >= 0
        out[ok, :3] = PAL[self.M[ok], i[ok]]
        out[ok, 3] = 255
        for (x, y), c in self.fijo.items():
            out[y, x, :3], out[y, x, 3] = c, 255
        return contornear(out, self.M) if contorno else out


def contornear(img, M):
    """Contorno selectivo: oscuro del propio material; en el borde superior, un tono más claro (como en SNES)."""
    a = img[..., 3] > 0
    out = img.copy()
    h, w = a.shape
    for y, x in zip(*np.nonzero(~a)):
        for nx, ny, arriba in ((x, y + 1, True), (x, y - 1, False), (x + 1, y, False), (x - 1, y, False)):
            if 0 <= nx < w and 0 <= ny < h and a[ny, nx]:
                m = M[ny, nx]
                if m < 0:
                    c = K
                elif arriba:
                    c = PAL[m, 1]
                else:
                    c = (PAL[m, 0] * .55 + K * .45).astype(np.uint8)
                out[y, x, :3], out[y, x, 3] = c, 255
                break
    return out


FUENTE = {  # 3×5 para rótulos de época
    "A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110", "E": "111100110100111",
    "G": "011100101101011", "I": "111010010010111", "L": "100100100100111", "M": "101111111101101", "N": "110101101101101",
    "O": "010101101101010", "P": "110101110100100", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010",
    "0": "111101101101111", "3": "111001011001111", "7": "111001010010010", " ": "000000000000000",
}


def texto(L, x, y, s, mat, v, esc=1):
    for ch in s:
        g = FUENTE[ch]
        for i, bit in enumerate(g):
            if bit == "1":
                for dy in range(esc):
                    for dx in range(esc):
                        L.px(x + (i % 3) * esc + dx, y + (i // 3) * esc + dy, mat, v)
        x += 4 * esc


def logo_sia(L, x, y, mat, v):
    """Tres nodos unidos alrededor de un vacío central (marcas.md); el lado inferior queda abierto."""
    for dx, dy in ((4, 0), (0, 7), (8, 7)):
        L.pinta(L.rect(x + dx, y + dy, x + dx + 2, y + dy + 2), mat, v)
    L.linea(x + 4, y + 3, x + 1, y + 7, mat, v)
    L.linea(x + 6, y + 3, x + 9, y + 7, mat, v)


# ======================================================================= escenario
def textura_suelo():
    v = 3.0 + .55 * (ruido(64, 64, 16, 1) - .5) + .35 * (ruido(64, 64, 4, 2) - .5) + .2 * (ruido(64, 64, 2, 3) - .5)
    for sy in (0, 32):
        for sx in (0, 32):
            v[sy:sy + 32, sx:sx + 32] += ((.12, -.18), (-.08, .2))[sy // 32][sx // 32]
    r = random.Random(4)
    for _ in range(40):
        x, y = r.randrange(64), r.randrange(64)
        v[y, x] = r.choice((1.5, 1.7, 1.9, 4.3))
    for j in (0, 32):                       # juntas de losa con bisel: línea oscura y labio claro
        v[j, :], v[:, j] = 1.9, 1.9
        v[(j + 1) % 64, :] += .35
        v[:, (j + 1) % 64] += .25
    for _ in range(6):                      # desconches en las juntas
        x, y = r.choice((0, 32)) + r.randrange(-1, 2), r.randrange(64)
        v[y % 64, x % 64] = 1.1
        v[y % 64, (x + 1) % 64] = 1.8
    return v


def textura_muro():
    """Cara de muro de 32×48: hormigón con marcas de encofrado (brutalismo), tubería de cobre y zócalo SIA."""
    L = Lamina(32, 48)
    n = ruido(32, 48, 4, 11)
    v = 3.25 - L.ys * .022 + .5 * (n - .5) + .35 * (ruido(32, 48, 2, 12) - .5)
    v[L.ys % 8 == 0] -= .55                 # tablillas de encofrado
    v[L.ys % 8 == 1] += .2
    v[L.xs == 0] -= .9                      # junta vertical cada 32 px
    v[L.xs == 1] += .25
    for (hx_, hy) in ((8, 4), (24, 12), (8, 36)):  # pasantes del encofrado
        v[hy:hy + 2, hx_:hx_ + 2] = .9
        v[hy + 2, hx_:hx_ + 2] += .6
    v[:3] -= np.array([1.2, .8, .4])[:, None]  # sombra bajo el dintel
    L.pinta(L.ys >= 0, "hormigon", v)
    for y, nivel in zip(range(19, 24), (1.6, 3.6, 4.7, 3.1, 1.8)):  # tubería de cobre
        L.pinta(L.ys == y, "cobre", nivel)
    L.V[24] -= .9
    for y, nivel in zip(range(27, 30), (2.2, 3.5, 1.6)):           # conducto de hierro
        L.pinta(L.ys == y, "hierro", nivel)
    L.V[30] -= .7
    for x0 in (20,):                                               # abrazadera
        L.pinta(L.rect(x0, 18, x0 + 2, 30), "hierro", 2.6)
        L.pinta(L.rect(x0, 18, x0, 30), "hierro", 3.8)
    L.pinta(L.ys == 36, "crema", 3.2)                              # zócalo corporativo SIA
    zocalo = (L.ys >= 37) & (L.ys <= 45)
    L.pinta(zocalo, "sia", 3.2 - (L.ys - 37) * .09 + .4 * (n - .5))
    gastado = zocalo & (ruido(32, 48, 2, 13) > .72)
    L.pinta(gastado, "hormigon", 2.4)
    L.pinta(L.ys >= 46, "hormigon", 1.5)
    return L.M.copy(), L.V.copy()


def banda_techo(ly, x, n):
    """Grosor del muro visto desde arriba: vacío con vigas, canto del dintel iluminado y sombra."""
    if ly < 10:
        viga = (x % 64) in range(20, 26)
        return ("hierro", (1.6 if (x % 64) == 20 else 1.1) if viga else 0.0)
    return {10: ("hormigon", 2.0 + n), 11: ("hormigon", 2.3 + n), 12: ("hormigon", 2.6 + n),
            13: ("hormigon", 4.3), 14: ("hormigon", 1.5), 15: ("hormigon", 1.0)}[ly]


def pintar_mapa():
    C = Lamina(ANCHO, ALTO)
    M, V, ys, xs = C.M, C.V, C.ys, C.xs
    tags = [["suelo"] * MW for _ in range(MH)]
    n1 = ruido(ANCHO, ALTO, 4, 21)
    n2 = ruido(ANCHO, ALTO, 2, 22)
    p1 = np.tile(ruido(32, 32, 4, 25), (6, 10))
    p2 = np.tile(ruido(32, 32, 2, 26), (6, 10))

    # --- suelo base y oclusión junto a los muros
    C.pinta(ys >= 0, "hormigon", np.tile(textura_suelo(), (3, 5))[:ALTO, :ANCHO])
    pie = np.where(xs >= 48, 64, 64 + (48 - xs))           # línea de apoyo del muro (recta y diagonal)
    d = ys - pie
    V[(d >= 0) & (d < 8)] -= ((8 - d) / 8 * 1.2)[(d >= 0) & (d < 8)]

    # --- grietas, mancha de aceite, rejilla de desagüe
    r = random.Random(31)
    for x, y, pasos in ((70, 150, 22), (190, 100, 14), (118, 178, 16)):
        for _ in range(pasos):
            C.px(x, y, "hormigon", 1.2)
            C.px(x + 1, y + 1, "hormigon", 3.9)
            x, y = x + r.choice((-1, 1, 1)), y + r.choice((0, 1))
    mancha = C.elipse(176, 162, 12, 5) & (n1 > .35)
    V[mancha] -= 1.0
    C.pinta(C.rect(92, 138, 107, 145), "hierro", 2.8)
    C.pinta(C.rect(93, 139, 106, 144) & (xs % 3 == 0), "hierro", .6)
    C.pinta(C.rect(92, 138, 107, 138), "hierro", 3.9)

    # --- franja de peligro frente a la compuerta y línea guía SIA hacia la pasarela
    franja = C.rect(130, 65, 173, 71) & (n2 < .82)
    C.pinta(franja & (((xs + ys) // 3) % 2 == 0), "ambar", 3.2 + .4 * (n1 - .5))
    C.pinta(franja & (((xs + ys) // 3) % 2 == 1), "hierro", 1.4)
    guia = (C.rect(150, 76, 152, 127) | C.rect(150, 125, 213, 127)) & (n2 < .8)
    C.pinta(guia, "sia", 3.5 + .5 * (n1 - .5))
    for cx in (186, 198, 210):                               # chevrones hacia la salida
        for k in range(3):
            C.px(cx - 3 + k, 122 + k, "crema", 3.6)
            C.px(cx - 3 + k, 130 - k, "crema", 3.6)

    for x0, y0, x1, y1 in ((112, 146, 158, 180), (170, 80, 214, 112)):   # zonas de carga (esquinas pintadas)
        for cx_, cy_, dx_, dy_ in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            for k in range(7):
                for g in range(2):
                    C.px(cx_ + k * dx_, cy_ + g * dy_, "ambar", 3.0)
                    C.px(cx_ + g * dx_, cy_ + k * dy_, "ambar", 3.0)

    # --- humedad, charco y musgo bajo la brecha
    humedo = C.elipse(40, 118, 34, 16)
    V[humedo] -= (.7 * (1 - ((xs[humedo] + .5 - 40) / 34) ** 2))
    musgo = humedo & (n1 > .55) & ~C.elipse(40, 118, 16, 7)
    C.pinta(musgo, "musgo", 2.6 + 1.2 * (n2 - .5))
    charco = C.elipse(42, 119, 16, 6) & (n1 > .25)
    C.pinta(charco, "azul", 2.2 + .5 * (n2 - .5))
    C.pinta(charco & (ys == 117) & (xs % 5 < 3), "azul", 4.4)  # reflejo de la luz de la brecha
    C.pinta(charco & (ys == 121) & (xs % 7 < 2), "azul", 3.6)

    # --- borde del foso con franja de peligro y umbral metálico de la pasarela
    banda = C.rect(216, 80, 223, ALTO - 1)
    C.pinta(banda & (((xs - ys) // 3) % 2 == 0), "ambar", 3.0 + .4 * (n1 - .5))
    C.pinta(banda & (((xs - ys) // 3) % 2 == 1), "hierro", 1.3)
    C.pinta(C.rect(216, 116, 223, 139), "acero", 3.2)
    C.pinta(C.rect(216, 116, 223, 116), "acero", 4.4)
    C.pinta(C.rect(216, 139, 223, 139), "acero", 1.8)

    # --- foso (nivel inferior) a la derecha
    fx = xs >= 224
    C.pinta(fx & (ys == 79), "hormigon", 4.4)                # canto iluminado de la cornisa
    cara = fx & (ys >= 80) & (ys < 96)
    C.pinta(cara, "hormigon", 2.3 - (ys - 80) * .07 + .4 * (p1 - .5))
    V[cara & ((ys - 80) % 6 == 0)] -= .5
    fondo = fx & (ys >= 96)
    C.pinta(fondo, "hormigon", 1.75 + .5 * (p1 - .5) + .3 * (p2 - .5))
    V[fondo & (ys < 102)] -= ((102 - ys) * .15)[fondo & (ys < 102)]
    V[fondo & (xs < 230)] -= ((230 - xs) * .13)[fondo & (xs < 230)]
    for px_ in (245, 279):                                   # bajantes de los depósitos
        C.pinta(C.rect(px_, 80, px_ + 4, 104), "cobre", 3.0)
        for k, nv in enumerate((1.6, 3.6, 4.6, 3.0, 1.8)):
            C.pinta(C.rect(px_ + k, 80, px_ + k, 104), "cobre", nv)
        V[(xs == px_ + 5) & (ys >= 80) & (ys <= 104)] -= .7
    C.pinta(C.rect(245, 100, ANCHO - 1, 104), "cobre", 3.0)
    for y, nv in zip(range(100, 105), (1.6, 3.6, 4.6, 3.0, 1.8)):
        C.pinta(C.rect(250, y, ANCHO - 1, y) | C.rect(284, y, ANCHO - 1, y), "cobre", nv)
    canal = fx & (ys >= 164) & (ys <= 174)                   # canal de agua
    C.pinta(canal, "azul", 2.0 + .5 * (p1 - .5))
    C.pinta(canal & (p2 > .8) & (xs % 4 != 0), "azul", 4.0)
    C.pinta(fx & (ys == 163), "hormigon", 3.3)
    C.pinta(fx & (ys == 175), "hormigon", 1.1)
    C.pinta(fx & ((ys == 162) | (ys == 176)) & (p1 > .6), "musgo", 3.0)
    for gx in (232, 296):                                    # rejillas
        C.pinta(C.rect(gx, 182, gx + 12, 189), "hierro", 2.6)
        C.pinta(C.rect(gx + 1, 183, gx + 11, 188) & (xs % 2 == 0), "hierro", .5)

    # --- pasarela metálica sobre el foso (filas 7–8)
    C.pinta(fx & (ys >= 105) & (ys <= 106), "hierro", 3.4)  # barandilla trasera
    C.pinta(fx & (ys == 105), "hierro", 4.5)
    C.pinta(fx & (ys >= 107) & (ys <= 115) & ((xs - 224) % 16 == 8), "hierro", 2.8)
    C.pinta(fx & (ys >= 107) & (ys <= 115) & ((xs - 224) % 16 == 9), "hierro", 1.6)
    C.pinta(fx & (ys == 111), "hierro", 2.2)
    rejilla = fx & (ys >= 116) & (ys <= 139)
    C.pinta(rejilla, "acero", 3.0)
    C.pinta(rejilla & ((xs % 4 == 1) | (ys % 4 == 1)) & (ys > 118) & (ys < 137), "acero", .9)
    C.pinta(fx & ((ys == 116) | (ys == 117)), "acero", 4.3)
    C.pinta(fx & (ys == 118), "acero", 3.4)
    C.pinta(fx & ((ys == 137) | (ys == 138)), "acero", 2.6)
    C.pinta(fx & (ys == 139), "acero", 1.6)
    C.pinta(fx & (ys >= 140) & (ys <= 145), "hierro", 1.7)   # larguero frontal con remaches
    C.pinta(fx & (ys == 140), "hierro", 3.2)
    C.pinta(fx & (ys == 142) & ((xs - 224) % 8 == 4), "hierro", 4.2)
    V[fx & (ys >= 146) & (ys <= 153)] -= 0.9                  # sombra de la pasarela sobre el foso
    for sx in (252, 300):                                    # pilares de apoyo
        C.pinta(C.rect(sx, 146, sx + 3, 162), "hierro", 2.2)
        C.pinta(C.rect(sx, 146, sx, 162), "hierro", 3.4)

    # --- muro del fondo y techo (filas 0–3) desde la columna 3
    Mf, Vf = textura_muro()
    nb = ruido(ANCHO, 16, 4, 23)
    for x in range(48, ANCHO):
        for y in range(0, 64):
            if y < 16:
                mat, nv = banda_techo(y, x, nb[y, x] - .5)
                M[y, x], V[y, x] = MI[mat], nv
            else:
                M[y, x], V[y, x] = Mf[y - 16, x % 32], Vf[y - 16, x % 32]

    # --- muro diagonal (columnas 0–2): la cara se desplaza 1 px abajo por cada px a la izquierda
    for x in range(0, 48):
        s = 48 - x
        for y in range(ALTO):
            ly = y - s
            if ly < 0:
                M[y, x], V[y, x] = MI["hierro"], 0.0
            elif ly < 16:
                mat, nv = banda_techo(ly, x, nb[ly, x] - .5)
                M[y, x], V[y, x] = MI[mat], nv
            elif ly < 64:
                M[y, x], V[y, x] = Mf[ly - 16, x % 32], Vf[ly - 16, x % 32] - .55
    C.pinta((xs == 48) & (ys >= 16) & (ys < 64), "hormigon", 1.2)  # arista de la esquina
    C.pinta((xs == 47) & (ys >= 17) & (ys < 65), "hormigon", 2.9)

    # --- brecha en el muro diagonal: se ve la ladera húmeda de la cordillera
    lyc = ys - (48 - xs) - 16
    borde = ruido(ANCHO, ALTO, 4, 24)
    hueco = (xs < 46) & (((xs + .5 - 23) / 12) ** 2 + ((lyc - 19) / 14) ** 2 + .45 * (borde - .5) < 1)
    C.pinta(hueco, "azul", 4.3 - (ys - 40) * .03)
    cresta = 50 + 4 * np.sin(xs * .5) + 2 * np.sin(xs * 1.7 + 1)
    C.pinta(hueco & (ys > cresta), "acero", 2.6 + .4 * (n1 - .5))
    C.pinta(hueco & (ys > cresta) & (ys < cresta + 2), "azul", 3.6)
    ladera = 57 + (xs - 6) * .3 + 2 * np.sin(xs * .9)
    C.pinta(hueco & (ys > ladera), "sia", 3.0 + .6 * (n2 - .5))
    follaje = hueco & (ys > ladera + 4 + 3 * np.sin(xs * 1.1)) & (n2 > .3)
    C.pinta(follaje, "musgo", 3.6 + 1.2 * (n1 - .5))
    sh = np.zeros_like(hueco)                                # canto roto: grosor del muro en sombra
    for dx, dy in ((1, 0), (0, 1), (1, 1), (2, 1)):
        sh |= np.roll(np.roll(~hueco, -dy, 0), -dx, 1) & hueco
    lit = np.zeros_like(hueco)
    for dx, dy in ((-1, 0), (0, -1)):
        lit |= np.roll(np.roll(~hueco, -dy, 0), -dx, 1) & hueco
    C.pinta(sh, "hormigon", 1.6)
    C.pinta(lit, "hormigon", 4.2)
    for x0, y0, x1, y1 in ((12, 50, 17, 46), (30, 68, 26, 64), (34, 49, 31, 52)):  # varillas de refuerzo
        C.linea(x0, y0, x1, y1, "oxido", 3.6)
    verdin = (xs < 48) & (lyc > 26) & (lyc < 48) & (n1 > .58) & ~hueco & (M == MI["hormigon"])
    C.pinta(verdin, "musgo", 2.6 + (n2 - .5))
    for x0 in (110, 238, 300):                               # chorreones de óxido bajo las abrazaderas
        chorro = (xs >= x0) & (xs <= x0 + 1) & (ys >= 41) & (ys < 41 + 10 + (x0 % 7)) & (M == MI["hormigon"])
        C.pinta(chorro, "oxido", 2.7 - (ys - 41) * .06)

    for cy in range(MH):                                     # etiquetas de los mosaicos
        for cx in range(MW):
            if cx >= 3 and cy == 0:
                tags[cy][cx] = "techo"
            elif cx >= 3 and cy <= 3:
                tags[cy][cx] = "muro"
            elif cx <= 2 and cy <= 6:
                tags[cy][cx] = "muro_diagonal"
            if cx >= 14 and cy >= 5:
                tags[cy][cx] = "pasarela" if cy in (6, 7, 8, 9) else "foso"
            if cx == 13 and cy >= 5:
                tags[cy][cx] = "borde_foso"
    return C, tags


# ======================================================================= objetos
def cilindro(L, x0, x1, y0, y1, mat, base=0.0):
    w = x1 - x0 + 1
    t = (L.xs - x0 + .5) / w
    nivel = np.clip(1.0 + 3.9 * (1 - ((t - .3) / .7) ** 2), .8, 4.9) + base
    sel = L.rect(x0, y0, x1, y1)
    L.pinta(sel, mat, nivel)
    return t


def deposito():
    L = Lamina(34, 70)
    L.pinta(L.rect(15, 0, 18, 12), "cobre", 3.0)              # tubería al techo
    for k, nv in enumerate((1.8, 3.8, 4.6, 2.2)):
        L.pinta(L.rect(15 + k, 0, 15 + k, 12), "cobre", nv)
    t = cilindro(L, 3, 30, 14, 61, "acero")
    tapa = L.elipse(17, 15, 14, 5)
    L.pinta(tapa, "acero", 4.2 - (L.ys - 10) * .12 - np.abs(L.xs - 14) * .03)
    L.pinta(L.elipse(17, 15, 14, 5) & ~L.elipse(17, 15.5, 12.5, 4), "acero", 2.0)
    for yb in (22, 52):                                       # zunchos de latón con remaches
        L.pinta(L.rect(3, yb, 30, yb + 2) & (L.M >= 0), "laton", np.clip(1 + 3.6 * (1 - ((t - .3) / .7) ** 2), .8, 4.8))
        L.pinta(L.rect(3, yb + 3, 30, yb + 3), "acero", 1.4)
        for xr in range(5, 30, 4):
            L.px(xr, yb + 1, "laton", 5)
    n = ruido(34, 70, 2, 41)
    oxido = L.rect(4, 42, 29, 51) & (n > .78)
    L.pinta(oxido, "oxido", 2.6 + n)
    for xr in (8, 26):                                        # chorreones
        L.pinta(L.rect(xr, 25, xr, 29 + xr % 5), "oxido", 1.9)
    L.pinta(L.rect(13, 30, 25, 40), "sia", 2.6)              # placa SIA
    L.pinta(L.rect(13, 30, 25, 30), "sia", 3.8)
    logo_sia(L, 14, 31, "crema", 3.8)
    L.pinta(L.elipse(8, 44, 4, 4), "laton", 3.6)              # manómetro
    L.pinta(L.elipse(8, 44, 3, 3), "crema", 4.2)
    L.fija(8, 43, "#B7493D"), L.fija(9, 42, "#B7493D")
    L.pinta(L.rect(30, 38, 33, 41), "hierro", 2.6)           # válvula lateral
    L.pinta(L.rect(31, 34, 31, 45), "rojo", 3.2)
    L.pinta(L.rect(29, 39, 33, 40), "rojo", 3.6)
    for xl in (5, 26):                                        # patas
        L.pinta(L.rect(xl, 61, xl + 3, 68), "hierro", 2.4)
        L.pinta(L.rect(xl, 61, xl, 68), "hierro", 3.5)
    L.pinta(L.rect(3, 58, 30, 61), "acero", 1.3)
    return L.imagen()


def estanteria(semilla):
    r = random.Random(semilla)
    L = Lamina(34, 50)
    L.pinta(L.rect(1, 2, 32, 47), "hierro", .6)              # fondo en penumbra
    for edge in (12, 27, 42):
        y = edge
        x = 3
        while x < 31:                                         # objetos apoyados en la balda
            tipo = r.choice(("caja", "caja", "caja", "frasco", "bidon", "hueco", "maletin"))
            if tipo == "hueco":
                x += r.randint(2, 4)
                continue
            w = {"caja": r.randint(5, 9), "frasco": 3, "bidon": 6, "maletin": 8}[tipo]
            h = {"caja": r.randint(5, 9), "frasco": 4, "bidon": 9, "maletin": 5}[tipo]
            w = min(w, 31 - x)
            if w < 3:
                break
            y0 = y - h
            if tipo == "caja":
                L.pinta(L.rect(x, y0, x + w - 1, y - 1), "carton", 3.0 + r.random() * .4)
                L.pinta(L.rect(x, y0, x + w - 1, y0 + 1), "carton", 4.2)
                L.pinta(L.rect(x + w - 1, y0, x + w - 1, y - 1), "carton", 2.0)
                if w > 5:
                    L.pinta(L.rect(x + 1, y0 + 3, x + 3, y0 + 3), "crema", 4.0)
            elif tipo == "frasco":
                L.pinta(L.rect(x, y0 + 1, x + 2, y - 1), "azul", 3.0)
                L.px(x, y0 + 1, "azul", 4.8)
                L.pinta(L.rect(x, y0, x + 2, y0), "hierro", 3.0)
            elif tipo == "bidon":
                cilindro(L, x, x + w - 1, y0, y - 1, r.choice(("sia", "oxido", "rojo")))
                L.pinta(L.rect(x, y0 + 3, x + w - 1, y0 + 3), "hierro", 2.0)
            else:
                L.pinta(L.rect(x, y0, x + w - 1, y - 1), "rojo", 2.8)
                L.pinta(L.rect(x, y0, x + w - 1, y0), "rojo", 4.0)
                L.pinta(L.rect(x + 2, y0 - 1, x + w - 3, y0 - 1), "hierro", 3.0)
                L.pinta(L.rect(x, y0 + 2, x + w - 1, y0 + 2), "hierro", 1.8)
            x += w + r.randint(0, 1)
        L.pinta(L.rect(1, edge, 32, edge + 1), "acero", 3.6)   # balda: canto iluminado y sombra inferior
        L.pinta(L.rect(1, edge, 32, edge), "acero", 4.6)
        L.pinta(L.rect(1, edge + 2, 32, edge + 2), "hierro", .4)
    for xu in (0, 31):                                        # montantes perforados
        L.pinta(L.rect(xu, 0, xu + 2, 49), "acero", 2.8)
        L.pinta(L.rect(xu, 0, xu, 49), "acero", 4.0)
        L.pinta(L.rect(xu + 1, 0, xu + 1, 49) & (L.ys % 4 == 2), "hierro", .8)
    L.pinta(L.rect(0, 0, 33, 1), "acero", 4.2)                # balda superior vista desde arriba
    return L.imagen()


def palet_cajas():
    L = Lamina(36, 32)
    for x0 in range(1, 35, 6):                                # palé
        L.pinta(L.rect(x0, 27, x0 + 4, 30), "carton", 2.0)
        L.pinta(L.rect(x0, 27, x0 + 4, 27), "carton", 3.2)
    L.pinta(L.rect(1, 25, 34, 26), "carton", 2.8)
    L.pinta(L.rect(1, 25, 34, 25), "carton", 3.8)
    for x0, y0, w, h in ((2, 12, 15, 13), (18, 14, 15, 11), (8, 2, 14, 11)):
        L.pinta(L.rect(x0, y0, x0 + w - 1, y0 + h - 1), "carton", 3.0)
        L.pinta(L.rect(x0, y0, x0 + w - 1, y0 + 2), "carton", 4.0)     # tapa vista desde arriba
        L.pinta(L.rect(x0, y0 + 3, x0 + w - 1, y0 + 3), "carton", 2.2)
        for yy in range(y0 + 6, y0 + h, 3):                   # tablas
            L.pinta(L.rect(x0, yy, x0 + w - 1, yy), "carton", 2.4)
        L.pinta(L.rect(x0, y0, x0, y0 + h - 1), "carton", 4.2)
        L.pinta(L.rect(x0 + w - 1, y0 + 3, x0 + w - 1, y0 + h - 1), "carton", 1.8)
    logo_sia(L, 21, 16, "sia", 3.2)
    texto(L, 3, 18, "07", "sia", 3.0)
    L.pinta(L.rect(13, 2, 14, 25), "hierro", 2.6)             # fleje
    L.pinta(L.rect(13, 2, 13, 25), "hierro", 3.8)
    return L.sombrear(.3, .3, 0).imagen()


def bidones():
    L = Lamina(24, 22)
    cilindro(L, 11, 21, 1, 17, "oxido")
    L.pinta(L.elipse(16, 2, 5.5, 2), "oxido", 3.8)
    cilindro(L, 2, 12, 5, 21, "sia")
    L.pinta(L.elipse(7, 6, 5.5, 2), "sia", 4.0)
    L.pinta(L.elipse(8, 6, 1.2, 1), "hierro", 1.5)
    for y in (10, 16):
        L.pinta(L.rect(2, y, 12, y), "sia", 1.8)
    L.pinta(L.rect(4, 12, 6, 14), "crema", 3.8)
    for y in (6, 12):
        L.pinta(L.rect(13, y, 21, y), "oxido", 1.8)
    return L.imagen()


def terminal():
    L = Lamina(20, 34)
    L.pinta(L.rect(1, 5, 18, 32), "sia", 3.0 - (L.ys - 5) * .035)
    L.pinta(L.rect(1, 2, 18, 5), "sia", 4.2)                  # techo del mueble
    L.pinta(L.rect(1, 6, 1, 32), "sia", 4.0)
    L.pinta(L.rect(18, 6, 18, 32), "sia", 1.8)
    L.pinta(L.rect(3, 7, 16, 17), "hierro", 1.6)              # bisel de la pantalla
    L.pinta(L.rect(3, 7, 16, 7), "hierro", .6)
    for y in range(8, 17):                                    # pantalla emisiva (color fijo)
        for x in range(4, 16):
            L.fija(x, y, "#2b4527" if (y % 2) else "#3a5a33")
    for y, w in ((9, 8), (11, 10), (13, 6)):
        for x in range(5, 5 + w):
            L.fija(x, y, "#A1BF82")
    L.fija(11, 13, "#f4fbe6"), L.fija(12, 13, "#f4fbe6")
    L.pinta(L.rect(2, 19, 17, 21), "crema", 3.0)              # teclado
    L.pinta(L.rect(2, 19, 17, 19), "crema", 4.2)
    L.pinta(L.rect(3, 20, 16, 20) & (L.xs % 2 == 0), "crema", 1.8)
    L.pinta(L.rect(2, 24, 17, 24), "crema", 3.6)              # filete crema
    logo_sia(L, 5, 25, "crema", 3.8)
    L.pinta(L.rect(15, 26, 16, 31) & (L.ys % 2 == 0), "sia", 1.4)
    L.fija(16, 3, "#d3e8b8")
    L.pinta(L.rect(18, 27, 19, 33), "hierro", 2.0)            # cable
    return L.imagen()


def compuerta():
    L = Lamina(50, 54)
    L.pinta(L.rect(1, 6, 48, 53), "hormigon", 2.2)           # derrame del vano
    L.pinta(L.rect(1, 6, 4, 53), "hormigon", 3.6)
    L.pinta(L.rect(45, 6, 48, 53), "hormigon", 1.4)
    L.pinta(L.rect(1, 6, 48, 9), "hormigon", 1.0)
    marco = L.rect(5, 10, 44, 53) & ~L.rect(8, 13, 41, 53)
    L.pinta(marco & (((L.xs + L.ys) // 3) % 2 == 0), "ambar", 3.1)
    L.pinta(marco & (((L.xs + L.ys) // 3) % 2 == 1), "hierro", 1.3)
    hoja = L.rect(8, 13, 41, 52)
    L.pinta(hoja, "acero", 2.9 - (L.ys - 13) * .02)
    for y in range(17, 52, 8):                                # costillas de refuerzo
        L.pinta(L.rect(8, y, 41, y), "acero", 4.2)
        L.pinta(L.rect(8, y + 1, 41, y + 1), "acero", 1.6)
    for y in range(15, 52, 8):
        for x in (10, 22, 27, 39):
            L.px(x, y, "acero", 4.8)
    L.pinta(L.rect(24, 13, 25, 52), "hierro", .8)             # junta de las hojas
    L.pinta(L.elipse(25, 33, 6, 6) & ~L.elipse(25, 33, 4, 4), "laton", 3.4)  # volante de cierre
    L.pinta(L.elipse(25, 33, 6, 6) & ~L.elipse(25, 33, 4, 4) & (L.ys < 31), "laton", 4.6)
    L.pinta(L.rect(24, 28, 25, 38) | L.rect(20, 32, 30, 33), "laton", 3.0)
    L.pinta(L.elipse(25, 33, 1.6, 1.6), "laton", 4.8)
    texto(L, 11, 16, "03", "crema", 3.6, esc=2)
    n = ruido(50, 54, 2, 51)
    L.pinta(hoja & (n > .86) & (L.ys > 40), "oxido", 2.2)
    L.pinta(L.rect(8, 51, 41, 53), "hierro", 2.4)
    L.pinta(L.rect(21, 0, 28, 5), "hierro", 2.2)              # baliza de alarma
    for x in range(22, 28):
        for y in range(1, 4):
            L.fija(x, y, "#d1715c" if y == 1 else "#B7493D")
    return L.imagen()


def cartel_sia():
    L = Lamina(66, 40)
    L.pinta(L.rect(1, 1, 64, 30), "sia", 2.3)
    L.pinta(L.rect(1, 1, 64, 1) | L.rect(1, 1, 1, 30), "crema", 3.4)
    L.pinta(L.rect(1, 30, 64, 30) | L.rect(64, 1, 64, 30), "crema", 2.2)
    L.pinta(L.rect(3, 3, 62, 3), "crema", 2.8)
    n = ruido(66, 40, 4, 61)
    L.pinta(L.rect(2, 4, 63, 29) & (n > .8), "sia", 1.8)              # manchas de humedad
    logo_sia(L, 5, 6, "terminal", 3.8)
    texto(L, 19, 6, "SIA", "crema", 4.2, esc=2)
    texto(L, 5, 18, "EL CRECIMIENTO", "crema", 3.6)
    texto(L, 5, 24, "ES LIBERTAD", "crema", 3.6)
    pelado = L.rect(50, 1, 64, 12) & ((L.xs - 50) - (L.ys - 1) * 1.2 > 4) & (L.M >= 0)
    L.pinta(pelado, "hormigon", 3.0 + ruido(66, 40, 2, 62))
    for x, y in ((3, 3), (62, 3), (3, 28), (62, 28)):
        L.px(x, y, "laton", 4.6)
    for x in (4, 61):                                         # chorreones de óxido bajo los pernos
        L.pinta(L.rect(x, 31, x, 31 + 4 + x % 5), "oxido", 2.6)
    return L.imagen()


def lampara():
    L = Lamina(12, 11)
    L.pinta(L.rect(5, 0, 6, 2), "hierro", 2.6)
    L.pinta(L.elipse(6, 6, 4.5, 4.2), "hierro", 2.2)
    for x, y in ((4, 5), (5, 5), (6, 5), (7, 5), (5, 6), (6, 6), (5, 4), (6, 4), (4, 6), (7, 6)):
        L.fija(x, y, "#fff2c8" if (x, y) in ((5, 5), (6, 5)) else "#f2cf86")
    L.pinta(L.rect(3, 3, 8, 3) | L.rect(3, 8, 8, 8), "hierro", 3.4)
    return L.imagen()


def ventilador():
    L = Lamina(28, 28)
    aro = L.elipse(14, 14, 13, 13)
    L.pinta(aro, "hierro", 2.6)
    L.pinta(aro & (L.ys < 12) & ~L.elipse(14, 14, 11, 11), "hierro", 3.8)
    L.pinta(L.elipse(14, 14, 11, 11), "hierro", .5)
    ang = np.arctan2(L.ys + .5 - 14, L.xs + .5 - 14)
    rad = np.hypot(L.ys + .5 - 14, L.xs + .5 - 14)
    pala = L.elipse(14, 14, 10.5, 10.5) & (np.sin(4 * ang + rad * .18) > .35)
    L.pinta(pala, "acero", 2.4 + 1.6 * np.clip(-np.sin(ang + .8), 0, 1))
    L.pinta(L.elipse(14, 14, 3, 3), "laton", 3.4)
    L.px(13, 13, "laton", 4.8)
    for x, y in ((14, 2), (2, 14), (25, 14), (14, 25)):
        L.px(x, y, "laton", 4.4)
    return L.imagen()


def baranda():
    L = Lamina(98, 16)
    for x in range(8, 98, 16):
        L.pinta(L.rect(x, 2, x + 1, 14), "hierro", 2.4)
        L.pinta(L.rect(x, 2, x, 14), "hierro", 3.6)
    L.pinta(L.rect(0, 2, 97, 3), "hierro", 3.2)
    L.pinta(L.rect(0, 2, 97, 2), "hierro", 4.5)
    L.pinta(L.rect(0, 8, 97, 8), "hierro", 2.6)
    L.pinta(L.rect(0, 2, 97, 3) & (ruido(98, 16, 2, 71) > .75), "oxido", 3.0)
    return L.imagen()


def carretilla():
    L = Lamina(24, 18)
    L.pinta(L.rect(1, 13, 15, 14), "hierro", 2.6)
    L.pinta(L.rect(1, 13, 15, 13), "hierro", 3.8)
    L.pinta(L.rect(13, 7, 19, 15), "rojo", 3.0)
    L.pinta(L.rect(13, 7, 19, 8), "rojo", 4.0)
    L.pinta(L.rect(19, 9, 19, 15), "rojo", 1.8)
    L.linea(17, 7, 21, 1, "hierro", 2.8, 2)
    L.pinta(L.rect(19, 0, 23, 1), "rojo", 3.6)
    L.pinta(L.elipse(15, 16, 2, 1.6), "hierro", 1.6)
    return L.imagen()


def escombros(semilla):
    r = random.Random(semilla)
    L = Lamina(28, 14)
    for _ in range(7):
        cx, cy, rx, ry = r.uniform(5, 23), r.uniform(6, 11), r.uniform(2, 5), r.uniform(1.5, 3)
        trozo = L.elipse(cx, cy, rx, ry) & (ruido(28, 14, 2, r.randrange(999)) > .25)
        L.pinta(trozo, "hormigon", 3.0 + r.uniform(-.4, .4))
    L.linea(8, 4, 13, 9, "oxido", 3.4)
    L.linea(19, 3, 17, 9, "oxido", 3.0)
    return L.sombrear().imagen()


def planta(tipo, semilla):
    r = random.Random(semilla)
    if tipo == "helecho":
        L = Lamina(20, 16)
        for a in np.linspace(-2.6, -.5, 6):
            largo = r.uniform(6, 9)
            for i in range(int(largo)):
                x, y = 10 + np.cos(a) * i, 15 + np.sin(a) * i + i * i * .05
                L.px(int(x), int(y), "musgo", 3.2)
                if i % 2 and i > 1:
                    L.px(int(x - np.sin(a) * 1.6), int(y + np.cos(a) * 1.6), "musgo", 3.8)
                    L.px(int(x + np.sin(a) * 1.6), int(y - np.cos(a) * 1.6), "sia", 3.4)
    elif tipo == "enredadera":
        L = Lamina(14, 44)
        x = 6.0
        for y in range(44):
            x += r.uniform(-.6, .6)
            x = min(max(x, 3), 10)
            L.px(int(x), y, "oliva", 2.4)
            if r.random() < .55:
                lado = r.choice((-1, 1))
                L.px(int(x) + lado, y, "musgo", 3.8)
                L.px(int(x) + 2 * lado, y + 1, "musgo", 3.0)
    else:
        L = Lamina(28, 14)
        for _ in range(26):
            x0 = r.uniform(3, 25)
            alto = r.uniform(4, 11)
            inc = r.uniform(-.5, .5)
            for i in range(int(alto)):
                L.px(int(x0 + inc * i), 13 - i, r.choice(("musgo", "oliva")), 2.6 + i * .15)
    return L.sombrear(.4, .4, 0).imagen(tramado=0)


# ======================================================================= personajes
ING_LEY = {
    "h": ("ambar", 3.2), "H": ("ambar", 2.0), "L": "#fff2c8", "g": ("hierro", 3.0), "z": ("azul", 4.0),
    "k": ("pelo", 3.0), "f": ("piel", 3.2), "q": ("piel", 2.0), "e": "#1d1714", "n": ("rojo", 3.2),
    "j": ("sia", 3.3), "J": ("sia", 2.2), "v": ("crema", 4.0), "c": ("terminal", 4.0), "w": ("oxido", 2.2),
    "t": ("acero", 4.0), "p": ("tela", 3.0), "P": ("tela", 2.0), "b": ("oxido", 1.3), "m": ("carton", 2.8),
    "M": ("carton", 1.9), "r": ("hierro", 3.0), "A": ("hierro", 4.0), "R": "#d3e8b8",
}
ING_24 = """
..................A.....
..................A.....
..................R.....
..........hhhh....r.....
........hhhhhhhh..r.....
.......hhLLhhhhhh.r.....
.......hhLLhhhhhhhr.....
......gzzgggggzzgrr.....
......HHHHHHHHHHHHHr....
......mkkffffffkkmm.....
......mkfeffffefkmm.....
......mkfeffffefkmm.....
......mmffffffffmmM.....
.......mfqfqqfqfmMM.....
........ffffffff.MM.....
......mnnnnnnnnnmMM.....
.....mjjnnnnnnjjjjm.....
....mjjjvjjnjvjjjjjM....
....jjjjvjjjjvjjjjjJ....
...jjJjjvjcjjvjjjjJjj...
...jJjjjvjjjjvjjjjJjj...
...ffJwwwwwwwwwwwwJff...
...ff.wwtwwwwwwtww.ff...
..ttf.pppppppppppp..f...
..t...ppppppPpppppp.....
..t...pppppPPpppppp.....
......ppppp..ppppp......
......ppppp..PPppp......
......ppppp..ppppp......
.....bbbbbb..bbbbbb.....
.....bbbbbb..bbbbbb.....
"""
ING_16 = """
.............A..
.............R..
......hhhh...r..
....hhLLhhhh.r..
...gzzgggzzghr..
...HHHHHHHHHHr..
...mkfffffkmmM..
...mkefffefkmM..
...mmfffffffmM..
....mfqqqqfmMM..
....mnnnnnnmM...
...jjvnnnnvjjJ..
..jjjvjcjjvjjj..
..fJwwwwwwwwJf..
..t.wwtwwwww.f..
..t.pppppppp....
....pppPpppp....
....ppp..ppp....
....ppp..ppp....
...bbbb..bbbb...
...bbbb..bbbb...
"""


def de_texto(arte, ley, w, h):
    filas = [f for f in arte.strip("\n").split("\n")]
    L = Lamina(w + 2, h + 2)
    oy = h - len(filas) + 1
    for y, fila in enumerate(filas):
        for x, ch in enumerate(fila):
            if ch in ley:
                v = ley[ch]
                if isinstance(v, str):
                    L.fija(x + 1, y + oy, v)
                else:
                    L.px(x + 1, y + oy, v[0], v[1])
    return L


def ingeniero(arte, w, h):
    return de_texto(arte, ING_LEY, w, h).sombrear(.7, .8, .5).imagen(tramado=0)


def capsula(xs, ys, ax, ay, bx, by, ra, rb):
    pax, pay, bax, bay = xs - ax, ys - ay, bx - ax, by - ay
    t = np.clip((pax * bax + pay * bay) / (bax * bax + bay * bay), 0, 1)
    return np.hypot(pax - bax * t, pay - bay * t) - (ra + (rb - ra) * t)


def mutante():
    """Criatura de laboratorio SIA, de frente y encorvada: cabeza baja entre los hombros, brazo izquierdo
    hipertrofiado y calcificado, brazo derecho atrofiado con grillete, tumor dorsal con púas y una sonda clavada."""
    W_, H_ = 52, 48
    L = Lamina(W_, H_)
    xs = L.xs + .5 + 1.2 * (ruido(W_, H_, 4, 81) - .5)
    ys = L.ys + .5 + 1.2 * (ruido(W_, H_, 4, 82) - .5)
    partes = {
        "torso": capsula(xs, ys, 26, 22, 35, 27, 10.5, 8.5),
        "joroba": capsula(xs, ys, 21, 12, 23, 13, 6, 5.5),
        "cabeza": capsula(xs, ys, 21, 31, 25, 30, 5, 5.2),
        "mandibula": capsula(xs, ys, 20, 37, 26, 37, 2.8, 3),
        "brazo": capsula(xs, ys, 16, 20, 8, 32, 7, 5.2),
        "antebrazo": capsula(xs, ys, 8, 32, 7, 41, 5.2, 4.4),
        "mano": capsula(xs, ys, 3, 44, 11, 44, 2.6, 2.6),
        "bracito": capsula(xs, ys, 35, 30, 37, 37, 2.8, 2.1),
        "bracito2": capsula(xs, ys, 37, 37, 35, 41, 2.1, 1.7),
        "pierna": capsula(xs, ys, 40, 31, 42, 40, 5.5, 4),
        "pie": capsula(xs, ys, 42, 40, 44, 45, 4, 2.8),
        "pierna2": capsula(xs, ys, 30, 34, 29, 42, 4.5, 3.3),
        "pie2": capsula(xs, ys, 29, 42, 27, 45, 3.3, 2.5),
    }
    ds = np.stack(list(partes.values()))
    orden = np.sort(ds, axis=0)
    d = -1.2 * np.log(np.exp(-ds / 1.2).sum(axis=0))          # unión suave estrecha: las masas no se funden
    cuerpo = d < 0
    alto = np.sqrt(np.clip(-d, 0, None)) * 2.4
    gy, gx = np.gradient(alto)
    nl = np.sqrt(gx * gx + gy * gy + 1)
    luz = np.array([-.55, -.65, .52]) / np.linalg.norm([-.55, -.65, .52])
    lam = np.clip((-gx * luz[0] - gy * luz[1] + luz[2]) / nl, 0, 1)
    nivel = .6 + 4.2 * lam ** 1.5
    L.pinta(cuerpo, "carne", nivel)
    pliegue = cuerpo & (orden[1] - orden[0] < 1.1) & (orden[1] < .6)  # pliegues donde se tocan dos masas
    L.V[pliegue] = np.minimum(L.V[pliegue], 1.1)
    n = ruido(W_, H_, 2, 83)
    L.pinta(cuerpo & (n > .76) & (L.ys < 28) & ~pliegue, "oxido", 2.4)
    brazo = np.minimum(partes["brazo"], partes["antebrazo"])
    placas = cuerpo & (brazo < -1.2) & ((L.xs + L.ys * 2) % 6 != 0) & (ys < 24 + (24 - xs) * .5)
    L.pinta(placas, "hueso", np.clip(nivel + .3, 0, 5))
    for x0, y0, h in ((16, 9, 4), (20, 6, 5), (25, 7, 4), (30, 11, 4), (35, 15, 3), (39, 19, 3)):  # púas
        for i in range(h):
            L.px(x0 - i // 2, y0 - i, "hueso", 4.3 - i * .35)
            L.px(x0 - i // 2 + 1, y0 - i, "hueso", 2.4)
    for x, y in ((29, 21), (31, 24), (33, 27)):                              # costillas bajo la piel
        L.linea(x, y, x + 3, y + 1, "carne", 3.9)
        L.linea(x, y + 1, x + 3, y + 2, "carne", 1.6)
    L.pinta(L.rect(18, 34, 27, 35) & cuerpo, "carne", .2)                     # boca abierta
    for x in range(18, 28):
        if x % 2 == 0:
            L.px(x, 34, "hueso", 4.4)
        else:
            L.px(x, 35, "hueso", 3.4)
    for x, y, c in ((19, 29, "#f2cf86"), (22, 28, "#fff2c8"), (25, 29, "#f2cf86"), (21, 31, "#d7a34d")):  # ojos en racimo
        L.fija(x, y, c)
    L.fija(23, 28, "#B7493D")
    for x, y in ((22, 10), (25, 13), (19, 14), (33, 19), (37, 23), (13, 22)):  # pústulas bioluminiscentes
        L.fija(x, y, "#d3e8b8"), L.fija(x + 1, y, "#A1BF82"), L.fija(x, y + 1, "#7fd07a")
    for x, y in ((9, 35), (8, 37), (9, 39), (7, 30)):                         # venas
        L.fija(x, y, "#4e7443")
    L.pinta(L.rect(34, 33, 39, 35) & cuerpo, "hierro", 2.6)                   # grillete SIA con placa
    L.pinta(L.rect(34, 33, 39, 33) & cuerpo, "hierro", 3.9)
    L.px(38, 36, "crema", 3.8), L.px(39, 36, "crema", 3.4), L.px(38, 37, "crema", 3.0)
    L.linea(31, 16, 40, 5, "hierro", 2.8, 2)                                 # sonda clavada en la espalda
    L.px(40, 4, "hierro", 4.4), L.px(41, 4, "hierro", 2.0)
    L.px(31, 17, "rojo", 2.2), L.px(30, 17, "rojo", 2.8)
    for x, y in ((2, 45), (5, 46), (8, 46), (11, 45)):                        # garras
        L.px(x, y, "hueso", 4.4), L.px(x, y + 1, "hueso", 2.6)
    return L.imagen(tramado=.3)


# ======================================================================= montaje
SPRITES = {}


def objetos():
    SPRITES.update({
        "compuerta": compuerta(), "deposito": deposito(), "terminal": terminal(), "cartel_sia": cartel_sia(),
        "lampara": lampara(), "ventilador": ventilador(), "baranda": baranda(), "carretilla": carretilla(),
        "estanteria_a": estanteria(1), "estanteria_b": estanteria(2), "estanteria_c": estanteria(3),
        "palet_cajas": palet_cajas(), "bidones": bidones(), "escombros_a": escombros(1), "escombros_b": escombros(2),
        "helecho": planta("helecho", 1), "enredadera": planta("enredadera", 2), "matorral": planta("matorral", 3),
        "ingeniero": ingeniero(ING_24, 24, 32), "ingeniero_16": ingeniero(ING_16, 16, 24), "mutante": mutante(),
    })


# nombre, x (izquierda), base (y del punto de apoyo), ancho de la sombra de contacto (0 = sin sombra), en mundo de 320×192
COLOCACION = [
    ("cartel_sia", 56, 50, 0), ("compuerta", 127, 65, 0), ("lampara", 146, 14, 0), ("ventilador", 194, 44, 0),
    ("lampara", 214, 30, 0), ("enredadera", 113, 60, 0), ("deposito", 230, 79, 28), ("deposito", 264, 79, 28),
    ("terminal", 180, 74, 16), ("bidones", 202, 79, 18), ("estanteria_a", 50, 100, 34), ("estanteria_b", 84, 100, 34),
    ("estanteria_c", 34, 150, 34), ("estanteria_a", 68, 150, 34), ("palet_cajas", 118, 176, 34),
    ("palet_cajas", 176, 108, 34), ("carretilla", 160, 168, 18), ("escombros_a", 8, 98, 0), ("escombros_b", 50, 132, 0),
    ("helecho", 2, 104, 0), ("matorral", 58, 126, 0), ("helecho", 24, 92, 0), ("ingeniero", 140, 126, 14),
    ("mutante", 250, 179, 34), ("baranda", 223, 144, 0),
]
LUCES = [  # x, y, color, energía, radio (px de mundo); pulso = luz de alarma. Guían: brecha → compuerta → terminal → pasarela
    {"x": 151, "y": 22, "color": "#f2cf86", "energia": 1.6, "radio": 90},
    {"x": 151, "y": 16, "color": "#d1715c", "energia": 1.0, "radio": 30, "pulso": True},
    {"x": 190, "y": 54, "color": "#A1BF82", "energia": 1.3, "radio": 46},
    {"x": 220, "y": 36, "color": "#f2cf86", "energia": 1.3, "radio": 72},
    {"x": 34, "y": 104, "color": "#e8efe0", "energia": 1.6, "radio": 110},
    {"x": 304, "y": 124, "color": "#f2cf86", "energia": 1.1, "radio": 56},
    {"x": 272, "y": 166, "color": "#B7493D", "energia": 1.3, "radio": 70, "pulso": True},
    {"x": 266, "y": 152, "color": "#7fd07a", "energia": .6, "radio": 30},
]
PARTICULAS = [  # tipo, x, y, ancho, alto
    {"tipo": "polvo", "x": 20, "y": 60, "ancho": 70, "alto": 80},
    {"tipo": "vapor", "x": 261, "y": 38, "ancho": 4, "alto": 2},
    {"tipo": "goteo", "x": 300, "y": 100, "ancho": 20, "alto": 2},
]
HAZ = [[14, 40], [40, 44], [110, 150], [44, 156]]  # haz de luz de la brecha (polígono, px de mundo)


def cortar(img, tags):
    claves, mosaicos, etq, celdas = {}, [], [], [[0] * MW for _ in range(MH)]
    orden = sorted(((tags[y][x], y, x) for y in range(MH) for x in range(MW)))
    for tag, y, x in orden:
        t = img[y * T:(y + 1) * T, x * T:(x + 1) * T]
        k = t.tobytes()
        if k not in claves:
            claves[k] = len(mosaicos)
            mosaicos.append(t)
            etq.append(tag)
        celdas[y][x] = claves[k]
    cols = 16
    filas = (len(mosaicos) + cols - 1) // cols
    atlas = np.zeros((filas * T, cols * T, 4), np.uint8)
    for i, t in enumerate(mosaicos):
        atlas[(i // cols) * T:(i // cols + 1) * T, (i % cols) * T:(i % cols + 1) * T] = t
    return atlas, celdas, etq, cols


def sombra_contacto(lienzo, cx, cy, ancho):
    rx, ry = ancho / 2, max(ancho / 7, 2)
    y0, y1 = int(cy - ry), int(cy + ry) + 1
    for y in range(max(y0, 0), min(y1, lienzo.shape[0])):
        for x in range(max(int(cx - rx), 0), min(int(cx + rx) + 1, lienzo.shape[1])):
            q = ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2
            if q <= 1 and (q < .55 or (x + y) % 2 == 0):
                lienzo[y, x, :3] = (lienzo[y, x, :3] * .55).astype(np.uint8)


def componer(base):
    img = base.copy()
    items = []
    for nombre, x, b, s in COLOCACION:
        sp = SPRITES[nombre]
        items.append((b, nombre, x, sp, s))
    for b, nombre, x, sp, s in sorted(items, key=lambda i: i[0]):
        if s:
            sombra_contacto(img, x + sp.shape[1] / 2, b, s)
    for b, nombre, x, sp, s in sorted(items, key=lambda i: i[0]):
        y = b - sp.shape[0]
        h, w = sp.shape[:2]
        x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, ANCHO), min(y + h, ALTO)
        if x1 <= x0 or y1 <= y0:
            continue
        sub = sp[y0 - y:y1 - y, x0 - x:x1 - x]
        a = sub[..., 3:4] > 0
        img[y0:y1, x0:x1] = np.where(a, sub, img[y0:y1, x0:x1])
    return img


def guardar(arr, ruta, esc=1):
    im = Image.fromarray(arr)
    if esc != 1:
        im = im.resize((im.width * esc, im.height * esc), Image.NEAREST)
    im.save(ruta)


def hoja_personajes():
    """Comparación de escala: 16×24 frente a 24×32 junto al mutante, ×6."""
    piezas = [SPRITES["ingeniero_16"], SPRITES["ingeniero"], SPRITES["mutante"]]
    w = sum(p.shape[1] for p in piezas) + 8 * 4
    h = max(p.shape[0] for p in piezas) + 8
    lienzo = np.zeros((h, w, 4), np.uint8)
    lienzo[..., :3], lienzo[..., 3] = (58, 63, 58), 255
    x = 8
    for p in piezas:
        y = h - 4 - p.shape[0]
        a = p[..., 3:4] > 0
        lienzo[y:y + p.shape[0], x:x + p.shape[1]] = np.where(a, p, lienzo[y:y + p.shape[0], x:x + p.shape[1]])
        x += p.shape[1] + 8
    return lienzo


def hoja_atlas(atlas, etq, cols):
    esc = 4
    im = Image.fromarray(atlas).resize((atlas.shape[1] * esc, atlas.shape[0] * esc), Image.NEAREST)
    lienzo = Image.new("RGBA", (im.width, im.height + 40), (23, 29, 26, 255))
    lienzo.paste(im, (0, 0))
    d = ImageDraw.Draw(lienzo)
    resumen = {}
    for e in etq:
        resumen[e] = resumen.get(e, 0) + 1
    d.text((6, im.height + 12), "  ·  ".join(f"{k}: {v}" for k, v in resumen.items()), fill=(240, 235, 221, 255))
    return lienzo


def comparar():
    """Muestra anterior (PR #8) · nueva sin luz · nueva en Godot con luz, a 640×360 cada una."""
    rutas = [RAIZ / "docs/referencias-visuales/art-cor-01/muestra_almacen_3_4.png", DOC / "almacen_sin_luz.png",
             DOC / "godot_sin_efectos.png", DOC / "godot_con_efectos.png"]
    titulos = ["1 · PR #8 (ART-COR-01)", "2 · ART-COR-02 sin luz (Python)", "3 · ART-COR-02 en Godot sin efectos",
               "4 · ART-COR-02 en Godot con luz y partículas"]
    lienzo = Image.new("RGB", (1300, 790), (23, 29, 26))
    d = ImageDraw.Draw(lienzo)
    for i, (r, t) in enumerate(zip(rutas, titulos)):
        x, y = 10 + (i % 2) * 650, 10 + (i // 2) * 390
        lienzo.paste(Image.open(r).convert("RGB").resize((640, 360), Image.NEAREST), (x, y + 18))
        d.text((x, y + 2), t, fill=(240, 235, 221))
    lienzo.save(DOC / "comparacion.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    DOC.mkdir(parents=True, exist_ok=True)
    C, tags = pintar_mapa()
    base = C.imagen(contorno=False, tramado=.8, moteado=True)
    atlas, celdas, etq, cols = cortar(base, tags)
    guardar(atlas, OUT / "tiles_almacen.png")
    objetos()
    (DOC / "sprites").mkdir(exist_ok=True)
    for k, v in SPRITES.items():
        guardar(v, OUT / f"{k}.png")
        guardar(v, DOC / "sprites" / f"{k}.png", 4)  # ampliados para revisarlos en el PR
    datos = {
        "mosaico": T, "atlas_columnas": cols, "num_mosaicos": len(etq), "etiquetas": etq, "celdas": celdas,
        "objetos": [{"img": n, "x": x, "y": b - SPRITES[n].shape[0], "base": b, "sombra": s} for n, x, b, s in COLOCACION],
        "luces": LUCES, "particulas": PARTICULAS, "haz": HAZ,
    }
    (OUT / "almacen.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    vista = componer(base)[:VISIBLE]
    guardar(vista, DOC / "almacen_sin_luz.png", 4)
    guardar(base[:VISIBLE], DOC / "solo_mosaicos.png", 4)
    guardar(hoja_personajes(), DOC / "personajes_escala.png", 6)
    hoja_atlas(atlas, etq, cols).save(DOC / "atlas.png")
    print(f"mosaicos únicos: {len(etq)} de {MW * MH} celdas · sprites: {len(SPRITES)}")
    if "--comparar" in sys.argv:
        comparar()


if __name__ == "__main__":
    main()
