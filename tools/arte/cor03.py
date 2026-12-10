"""ART-COR-03 · Almacén SIA reconstruido con el patrón de construcción de Chrono Trigger.

Jerarquía de referencias (Mateo): 1) Akira Toriyama: personajes, criaturas y tecnología. 2) Chrono Trigger: sala,
mosaicos, perspectiva 3/4 y animación. 3) Metal Gear: compuertas, señalización e interfaz.
Todo es original y se dibuja aquí: no se lee ni se copia ningún píxel de material ajeno.

Reglas medidas en las hojas estudiadas:
  · sala de contorno irregular, cerrada por una cornisa cálida segmentada, esquinas a 45° y vacío negro fuera;
  · muro de ~3,5 mosaicos: sombra casi negra arriba, pilastras, rieles de tubería con brillo de 1 px y zócalo;
  · suelo muy oscuro de losas "acolchadas", siempre por debajo del muro en valor;
  · sprites con contorno oscuro, planos de sombra duros y brillos especulares.

Uso: python tools/arte/cor03.py  → assets/cor03/*  y  docs/referencias-visuales/art-cor-03/*
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from cor02 import EMBLEMA, cortar, hoja_atlas

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "assets" / "cor03"
DOC = RAIZ / "docs" / "referencias-visuales" / "art-cor-03"
T, MW, MH = 16, 20, 12
W, H, VISIBLE = MW * T, MH * T, 180


def rgb(s):
    return (int(s[1:3], 16), int(s[3:5], 16), int(s[5:7], 16), 255)


def rampa(s):
    return [rgb(c) for c in s.split()]


# Rampas de oscuro a claro, derivadas de la paleta del manual.
VACIO = rgb("#0c0d0e")
MURO = rampa("#101214 #1f2523 #303835 #475049 #626a5f #85867A #aeb09e #e2e0cc")
CORNISA = rampa("#100d0a #261d13 #413322 #614e35 #8c7754 #bfa97e #eaddb8")
SUELO = rampa("#0d100f #141917 #1b211f #232a27 #303a35 #414d46 #55635a")
ACERO = rampa("#0e1014 #20262e #38424c #55616b #7c8a92 #aab7bb #eaf2f2")
CREMA = rampa("#1c1a14 #5a5546 #938c74 #c6c0a6 #EAE7DA #ffffff")
SIA = rampa("#0c140e #1a281d #29362C #3f5636 #526B42 #7c9c62 #b0d090")
AMBAR = rampa("#231705 #573a0c #8c6016 #c48c22 #ecb83a #ffe390")
ROJO = rampa("#200807 #561813 #8c2a20 #B7493D #e4735a #ffb8a0")
COBRE = rampa("#1c0d07 #42200f #72381c #a9592c #d6864a #f6bc86")
FOSFORO = rampa("#04120a #0d3418 #1c6a2e #36b052 #86ee8a #e2ffe0")
AGUA = rampa("#06141e #0e3044 #19566e #2b879e #60c0c6 #c6f2ee")
OLIVA = rampa("#10140a #252c16 #3c4624 #596332 #7a8648 #a6b066")
CARNE = rampa("#17080e #371420 #5c222e #89363e #b45852 #e08e72")
HUESO = rampa("#241b12 #584730 #8b7552 #bda77c #e6d5aa #fff5d6")
BIO = rampa("#0e2a0c #20560f #46941c #7fd432 #c6fa6e #f4ffd0")

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


# ============================================================ herramientas
def lienzo(w, h):
    return np.zeros((h, w, 4), np.uint8)


def pinta(img, mask, color):
    img[mask] = color


def rect(img, x0, y0, x1, y1, color):
    img[max(y0, 0):y1 + 1, max(x0, 0):x1 + 1] = color


def px(img, x, y, color):
    if 0 <= y < img.shape[0] and 0 <= x < img.shape[1]:
        img[y, x] = color


def malla(img):
    return np.mgrid[0:img.shape[0], 0:img.shape[1]]


def elipse(img, cx, cy, rx, ry):
    ys, xs = malla(img)
    return ((xs + .5 - cx) / rx) ** 2 + ((ys + .5 - cy) / ry) ** 2 <= 1


def poligono(img, puntos):
    m = Image.new("L", (img.shape[1], img.shape[0]), 0)
    ImageDraw.Draw(m).polygon(puntos, fill=255, outline=255)
    return np.array(m) > 0


def redondo(img, x0, y0, x1, y1, r):
    m = Image.new("L", (img.shape[1], img.shape[0]), 0)
    ImageDraw.Draw(m).rounded_rectangle((x0, y0, x1, y1), r, fill=255)
    return np.array(m) > 0


def caja(img, x0, y0, x1, y1):
    ys, xs = malla(img)
    return (xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1)


def mover(m, dx, dy):
    """r[y, x] = m[y - dy, x - dx], sin dar la vuelta por los bordes."""
    r = np.zeros_like(m)
    h, w = m.shape
    r[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = m[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
    return r


def dilatar(m):
    return m | mover(m, 1, 0) | mover(m, -1, 0) | mover(m, 0, 1) | mover(m, 0, -1)


def forma(img, m, r, g=2, contorno=True):
    """Volumen con sombreado por planos (cel), luz arriba-izquierda y contorno del propio material."""
    n = len(r)
    base = n - 3
    if contorno:
        pinta(img, dilatar(m) & ~m, r[0])
    pinta(img, m, r[base])
    luz = m & ~mover(m, g, g)
    sombra = m & ~mover(m, -g, -g)
    pinta(img, luz, r[base + 1])
    pinta(img, sombra, r[base - 1])
    pinta(img, m & ~mover(m, -1, -1), r[max(base - 2, 1)])
    return m


def contorno_exterior(img, color):
    a = img[..., 3] > 0
    img[dilatar(a) & ~a] = color
    return img


def ascii_sprite(filas, leyenda):
    filas = filas.split()
    ancho = len(filas[0])
    img = lienzo(ancho, len(filas))
    for y, f in enumerate(filas):
        assert len(f) == ancho, (y, len(f), f)
        for x, c in enumerate(f):
            if c != ".":
                img[y, x] = leyenda[c]
    return img


FUENTE = {k: v for k, v in zip(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:-./ []>!", (
        "010101111101101 110101110101110 011100100100011 110101101101110 111100110100111 111100110100100 "
        "011100101101011 101101111101101 111010010010111 001001001101010 101101110101101 100100100100111 "
        "101111111101101 110101101101101 010101101101010 110101110100100 010101101110011 110101110101101 "
        "011100010001110 111010010010010 101101101101111 101101101101010 101101111111101 101101010101101 "
        "101101010010010 111001010100111 111101101101111 010110010010111 110001010100111 110001010001110 "
        "101101111001001 111100110001110 011100110101010 111001010010010 010101010101010 010101011001110 "
        "000010000010000 000000111000000 000000000000010 001001010100100 000000000000000 110100100100110 "
        "011001001001011 100010001010100 010010010000010").split())}


def texto(img, x, y, s, color, esc=1):
    for ch in s:
        for i, bit in enumerate(FUENTE[ch]):
            if bit == "1":
                rect(img, x + (i % 3) * esc, y + (i // 3) * esc, x + (i % 3) * esc + esc - 1,
                     y + (i // 3) * esc + esc - 1, color)
        x += 4 * esc


def emblema(img, x, y, color, talla="m"):
    for dy, fila in enumerate(EMBLEMA[talla].split()):
        for dx, ch in enumerate(fila):
            if ch == "#":
                px(img, x + dx, y + dy, color)


def franjas(img, m, paso=4):
    ys, xs = malla(img)
    par = ((xs + ys) // paso) % 2 == 0
    pinta(img, m & par, AMBAR[3])
    pinta(img, m & ~par, VACIO)


# ============================================================ sala
# Contorno del interior (muro del fondo + suelo). La entrada sale por abajo.
SALA = [(34, 12), (285, 12), (305, 32), (305, 143), (288, 160), (206, 160), (198, 152), (182, 152), (174, 160),
        (137, 160), (137, 196), (96, 196), (96, 160), (32, 160), (14, 142), (14, 32)]
ALTO_MURO = 56
SALIDA = (96, 121)          # filas de la pasarela que sale por la derecha
FOSO_X, FOSO_Y = 284, 134


def distancia_a_bordes(puntos):
    """Para cada píxel: distancia al lado más cercano del polígono y avance a lo largo de ese lado."""
    ys, xs = np.mgrid[0:H, 0:W] + .5
    dist = np.full((H, W), 1e9)
    avance = np.zeros((H, W))
    largo_previo = 0.0
    for (ax, ay), (bx, by) in zip(puntos, puntos[1:] + puntos[:1]):
        dx, dy = bx - ax, by - ay
        largo = float(np.hypot(dx, dy))
        t = np.clip(((xs - ax) * dx + (ys - ay) * dy) / largo ** 2, 0, 1)
        d = np.hypot(xs - ax - t * dx, ys - ay - t * dy)
        cerca = d < dist
        dist = np.where(cerca, d, dist)
        avance = np.where(cerca, largo_previo + t * largo, avance)
        largo_previo += largo
    return dist, avance


def muro_en(x, ly, sombra):
    """Color de la cara del muro en la columna x, a ly píxeles de su borde superior."""
    b = BAYER[ly % 4, x % 4]
    if ly < 3:
        n = 0
    elif ly < 9:
        n = 1 if b > (ly - 3) / 6 else 3
    elif ly < 29:
        n = 4 if (ly > 12 or b < (ly - 8) / 5) else 3
    elif ly < 31:
        n = 2
    elif ly < 38:
        return {31: MURO[1], 32: CORNISA[3], 33: CORNISA[6], 34: CORNISA[5], 35: CORNISA[4], 36: CORNISA[2],
                37: MURO[0]}[ly]
    elif ly < 40:
        n = 2
    elif ly < 47:
        n = 4 if b > (ly - 41) / 8 else 3
    elif ly == 47:
        n = 6
    elif ly < 51:
        n = 4
    else:
        n = 3 if b > (ly - 50) / 5 else 1
    if x % 24 == 5 and (9 <= ly < 29 or 39 <= ly < 47):
        n = 2
    if x % 24 == 6 and (9 <= ly < 29 or 39 <= ly < 47):
        n = 5
    return MURO[max(n - sombra, 0)]


def pilastra(img, x, top=12):
    for i, n in enumerate((0, 6, 5, 5, 5, 4, 4, 3, 2, 0)):
        rect(img, x + i, top + 3, x + i, top + ALTO_MURO - 1, MURO[n])
    for y0, y1 in ((top + 3, top + 9), (top + 29, top + 39), (top + 46, top + ALTO_MURO - 1)):
        rect(img, x - 2, y0, x + 11, y1, MURO[0])
        rect(img, x - 1, y0 + 1, x + 10, y1 - 1, MURO[3])
        rect(img, x - 1, y0 + 1, x + 10, y0 + 1, MURO[6])
        rect(img, x - 1, y0 + 2, x - 1, y1 - 1, MURO[5])
        for bx in (x + 1, x + 8):
            px(img, bx, y0 + 3, MURO[7])
            px(img, bx, y0 + 4, MURO[1])


def rejilla(img, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px(img, x, y, SUELO[5] if ((x + y) % 4 == 0 or (x - y) % 4 == 0) else SUELO[1])
    rect(img, x0, y0, x1, y0, MURO[5])
    rect(img, x0, y0, x0, y1, MURO[4])
    rect(img, x0, y1, x1, y1, SUELO[0])
    rect(img, x1, y0, x1, y1, SUELO[0])
    for cx, cy in ((x0 + 2, y0 + 2), (x1 - 2, y0 + 2), (x0 + 2, y1 - 2), (x1 - 2, y1 - 2)):
        px(img, cx, cy, MURO[7])


def pintar_sala():
    img = lienzo(W, H)
    img[:] = VACIO
    dentro = poligono(img, SALA)
    tope = np.where(dentro.any(0), dentro.argmax(0), H)   # primera fila interior de cada columna
    ys, xs = np.mgrid[0:H, 0:W]
    es_muro = dentro & (ys < tope[None, :] + ALTO_MURO) & (tope[None, :] < 40)

    # --- suelo acolchado
    for y in range(H):
        for x in range(W):
            if not dentro[y, x] or es_muro[y, x]:
                continue
            lx, ly = x % 16, y % 16
            d = min(lx, 15 - lx) + min(ly, 15 - ly)
            b = BAYER[y % 4, x % 4]
            if d == 0:
                n = 5
            elif d <= 2:
                n = 4
            elif d <= 5:
                n = 3 if b < (6 - d) / 4 else 2
            else:
                n = 2
            if lx == 0 or ly == 0:
                n = max(n, 1) if d <= 2 else 1
            img[y, x] = SUELO[n]
    # sombra al pie del muro
    for x in range(W):
        if tope[x] >= 40:
            continue
        pie = tope[x] + ALTO_MURO
        for k, n in enumerate((0, 0, 1, 1, 1)):
            y = pie + k
            if y < H and dentro[y, x] and (k < 3 or BAYER[y % 4, x % 4] < .6):
                img[y, x] = SUELO[n]

    # --- placas de rejilla bajo la maquinaria y en el paso
    rejilla(img, 228, 70, 291, 93)                           # plataforma de la recicladora
    rejilla(img, 100, 130, 132, 159)                         # paso desde la entrada

    # --- señalización: umbral de la compuerta, número de sector y flechas (Metal Gear)
    franjas(img, caja(img, 124, 70, 187, 75))
    rect(img, 124, 76, 187, 76, VACIO)
    for x in (134, 176):
        for y in range(80, 118, 6):
            rect(img, x, y, x + 1, y + 2, AMBAR[2])
    texto(img, 145, 82, "03", AMBAR[2], 3)
    for y in (136, 146):
        for k in range(5):
            px(img, 115 - k, y + k, CREMA[3])
            px(img, 116 + k, y + k, CREMA[3])
    for x0, y0, x1, y1 in ((188, 86, 226, 108),):                       # recuadro de la terminal
        for cx, cy, dx, dy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            for k in range(7):
                px(img, cx + k * dx, cy, AMBAR[3])
                px(img, cx, cy + k * dy, AMBAR[3])

    # --- derrame bio y cable de la terminal a la máquina
    moho = elipse(img, 24, 98, 13, 6) | elipse(img, 33, 102, 9, 4)
    moho &= dentro & ~es_muro
    pinta(img, moho, BIO[1])
    pinta(img, moho & ~mover(moho, 0, 1), BIO[3])
    pinta(img, moho & ~mover(moho, 0, -1), BIO[0])
    for x, y in ((21, 98), (30, 101), (26, 95)):
        px(img, x, y, BIO[4])
    for x in range(214, 244):
        y = int(88 + 5 * np.sin((x - 214) / 29 * np.pi))
        px(img, x, y, VACIO)
        px(img, x, y - 1, ACERO[3])
        px(img, x, y + 1, VACIO)

    # --- foso con cara de caída
    foso = dentro & (xs >= FOSO_X) & (ys >= FOSO_Y)
    pinta(img, foso, VACIO)
    cara = foso & (ys < FOSO_Y + 14)
    pinta(img, cara, MURO[1])
    pinta(img, cara & ((xs - FOSO_X) % 14 == 4), MURO[2])
    pinta(img, cara & ((xs - FOSO_X) % 14 == 3), MURO[0])
    for k, n in enumerate((1, 3, 5, 3, 1)):
        pinta(img, cara & (ys == FOSO_Y + 5 + k), COBRE[n])
    pinta(img, foso & (ys >= FOSO_Y + 14) & (ys < FOSO_Y + 18) & (BAYER[ys % 4, xs % 4] < .4), MURO[1])
    borde = dentro & (((xs >= FOSO_X - 6) & (xs < FOSO_X) & (ys >= FOSO_Y - 6)) |
                      ((ys >= FOSO_Y - 6) & (ys < FOSO_Y) & (xs >= FOSO_X - 6)))
    franjas(img, borde, 3)
    pinta(img, borde & ~mover(borde, 1, 1), VACIO)
    rect(img, FOSO_X, FOSO_Y, 304, FOSO_Y, ACERO[5])
    rect(img, FOSO_X, FOSO_Y + 1, 304, FOSO_Y + 1, ACERO[2])

    # --- muro
    for x in range(W):
        if tope[x] >= 40:
            continue
        sombra = 1 if (x < 34 or x > 285) else 0            # chaflanes en penumbra
        for ly in range(ALTO_MURO):
            y = tope[x] + ly
            if dentro[y, x]:
                img[y, x] = muro_en(x, ly, sombra)
    for x0 in (45, 63):                                      # rejillas de ventilación
        rect(img, x0, 52, x0 + 11, 58, MURO[0])
        for k in range(3):
            rect(img, x0 + 1, 53 + 2 * k, x0 + 10, 53 + 2 * k, MURO[5])
    for vx in (96, 101, 106, 196, 201):                      # ranuras
        rect(img, vx, 24, vx + 1, 34, MURO[1])
        rect(img, vx + 2, 24, vx + 2, 34, MURO[6])
    for x in (33, 110, 190, 276):
        pilastra(img, x)

    # --- cornisa segmentada
    dist, avance = distancia_a_bordes(SALA)
    perfil = {1: 0, 2: 5, 3: 4, 4: 3, 5: 1, 6: 4, 7: 3, 8: 2, 9: 0}
    for y in range(H):
        for x in range(W):
            if dentro[y, x]:
                continue
            d = int(dist[y, x]) + 1
            a = int(avance[y, x])
            seg, bloque = a % 13, a // 13
            if d <= 9:
                n = perfil[d]
                if seg == 0:
                    n = 0
                elif seg == 1 and n:
                    n = min(n + 1, 6)
                elif seg == 12:
                    n = max(n - 1, 0)
                if bloque % 4 == 2 and 2 <= d <= 8 and seg:   # abrazadera maciza
                    n = 6 if (seg == 2 or d == 2) else (1 if (seg == 11 or d == 8) else 3)
                    if seg in (6, 7) and d in (4, 5):
                        n = 6 if (seg, d) == (6, 4) else 1
                img[y, x] = CORNISA[n]
            elif d <= 13 and bloque % 4 == 2 and 2 <= seg <= 10:   # resaltes irregulares hacia el vacío
                n = 2 if d <= 11 else 1
                if seg == 2 or d == 10:
                    n = 3
                img[y, x] = CORNISA[n] if d < 13 else CORNISA[0]

    # --- pasarela de salida a la derecha
    y0, y1 = SALIDA
    rejilla(img, 292, y0, W - 1, y1)
    for y in (y0 - 5, y1 + 1):
        rect(img, 300, y, W - 1, y + 4, VACIO)
        franjas(img, caja(img, 300, y + 1, W - 1, y + 3), 3)
    # --- umbral de la entrada
    rect(img, 96, 160, 136, H - 1, MURO[2])
    for y in range(161, H, 4):
        rect(img, 99, y, 133, y, MURO[5])
        rect(img, 99, y + 1, 133, y + 1, MURO[0])
    for x in (96, 134):
        franjas(img, caja(img, x, 160, x + 2, H - 1), 3)

    tags = [["suelo"] * MW for _ in range(MH)]
    for cy in range(MH):
        for cx in range(MW):
            bloque = (slice(cy * T, (cy + 1) * T), slice(cx * T, (cx + 1) * T))
            if (~dentro[bloque]).all():
                tags[cy][cx] = "cornisa_o_vacio"
            elif (~dentro[bloque]).any():
                tags[cy][cx] = "borde"
            elif es_muro[bloque].any():
                tags[cy][cx] = "muro"
            elif cx * T >= FOSO_X - 8 and cy * T >= FOSO_Y - 8:
                tags[cy][cx] = "foso"
    return img, tags


# ============================================================ instalaciones (Metal Gear)
def compuerta(abierta=0):
    """Compuerta blindada de sector: marco macizo, dos hojas con cierre dentado, pistones y piloto de estado."""
    L = lienzo(64, 62)
    forma(L, poligono(L, [(1, 10), (9, 1), (54, 1), (62, 10), (62, 57), (1, 57)]), MURO[:7], 2)
    rect(L, 9, 13, 54, 55, VACIO)
    hoja = [AMBAR[0], ACERO[1], ACERO[2], ACERO[3], ACERO[4], ACERO[5]]
    for lado in (0, 1):
        puntos = ([(10, 14), (31, 14), (31, 27), (35, 31), (35, 39), (31, 43), (31, 54), (10, 54)] if lado == 0 else
                  [(33, 14), (53, 14), (53, 54), (33, 54), (33, 44), (37, 40), (37, 30), (33, 26)])
        m = poligono(L, puntos)
        m = mover(m, (-abierta if lado == 0 else abierta), 0) & caja(L, 10, 14, 53, 54)
        forma(L, m, hoja, 1)
        x0 = (12 if lado == 0 else 41) + (-abierta if lado == 0 else abierta)
        for y in (19, 48):
            for k in range(0, 10, 3):
                if 10 <= x0 + k <= 52:
                    px(L, x0 + k, y, ACERO[6])
                    px(L, x0 + k, y + 1, ACERO[0])
    if abierta == 0:
        texto(L, 15, 30, "0", CREMA[4], 3)
        texto(L, 41, 30, "3", CREMA[4], 3)
        franjas(L, caja(L, 11, 50, 30, 53) | caja(L, 34, 50, 52, 53), 3)
    # dintel con placa y chevrones
    rect(L, 9, 3, 54, 11, VACIO)
    franjas(L, caja(L, 11, 4, 22, 10) | caja(L, 41, 4, 52, 10), 3)
    rect(L, 24, 3, 39, 12, SIA[2])
    rect(L, 24, 3, 39, 3, SIA[5])
    emblema(L, 28, 5, CREMA[4], "p")
    # pistones y pilotos
    for x in (3, 58):
        rect(L, x, 18, x + 2, 44, ACERO[1])
        rect(L, x, 18, x, 44, ACERO[5])
        for y in (18, 30, 42):
            rect(L, x - 1, y, x + 3, y + 3, ACERO[3])
            rect(L, x - 1, y, x + 3, y, ACERO[6])
        rect(L, x, 12, x + 2, 14, ROJO[3] if not abierta else FOSFORO[4])
        px(L, x, 12, CREMA[5])
    # escalón con testigos
    rect(L, 5, 56, 58, 61, VACIO)
    rect(L, 6, 56, 57, 57, MURO[6])
    rect(L, 6, 58, 57, 60, MURO[3])
    for x in (9, 52):
        rect(L, x, 58, x + 2, 59, ROJO[3])
    return L


def lector():
    L = lienzo(12, 20)
    forma(L, redondo(L, 1, 1, 10, 18, 2), ACERO[:6], 1)
    rect(L, 3, 3, 8, 7, FOSFORO[0])
    rect(L, 4, 4, 7, 4, FOSFORO[3])
    for y in (10, 13):
        for x in (3, 5, 7):
            px(L, x, y, CREMA[4])
    rect(L, 3, 16, 8, 16, ROJO[3])
    return L


def camara():
    L = lienzo(18, 14)
    rect(L, 8, 0, 9, 5, ACERO[1])
    forma(L, poligono(L, [(3, 4), (13, 7), (11, 12), (1, 9)]), ACERO[:6], 1)
    forma(L, elipse(L, 3.5, 9, 2.6, 2.6), [ACERO[0], ACERO[0], ACERO[1], ACERO[2], ACERO[3]], 1)
    px(L, 3, 8, CREMA[5])
    px(L, 12, 8, ROJO[4])
    return L


def cartel_sector():
    L = lienzo(54, 26)
    rect(L, 0, 0, 53, 25, VACIO)
    rect(L, 1, 1, 52, 24, SIA[2])
    rect(L, 1, 1, 52, 1, CREMA[3])
    emblema(L, 4, 4, CREMA[4], "m")
    texto(L, 19, 4, "SECTOR", CREMA[4])
    texto(L, 19, 11, "ALMACEN", SIA[6])
    franjas(L, caja(L, 2, 19, 51, 23), 3)
    return L


def estante():
    L = lienzo(44, 46)
    rect(L, 2, 2, 41, 43, VACIO)
    for y in (3, 16, 29):                                     # fondo en sombra de cada balda
        rect(L, 4, y, 39, y + 9, ACERO[1])
    # mercancía: cajas de munición, bidones y botiquín
    def bulto(x, y, w, h, r):
        forma(L, caja(L, x, y, x + w - 1, y + h - 1), r, 1)
    verde = [OLIVA[0], OLIVA[1], OLIVA[2], OLIVA[3], OLIVA[4]]
    carton = [CORNISA[0], CORNISA[2], CORNISA[3], CORNISA[4], CORNISA[5]]
    rojo = [ROJO[0], ROJO[1], ROJO[2], ROJO[3], ROJO[4]]
    bulto(6, 6, 11, 7, verde)
    bulto(20, 5, 8, 8, carton)
    bulto(31, 7, 7, 6, rojo)
    bulto(6, 19, 8, 7, carton)
    bulto(17, 20, 12, 6, verde)
    forma(L, redondo(L, 32, 17, 37, 25, 2), ACERO[:6], 1)
    bulto(6, 32, 13, 7, verde)
    bulto(22, 31, 7, 8, rojo)
    bulto(31, 33, 7, 6, carton)
    for x, y in ((9, 8), (20, 22), (9, 34)):
        rect(L, x, y, x + 4, y, AMBAR[4])
    px(L, 34, 9, CREMA[5]); rect(L, 33, 10, 35, 10, CREMA[5]); px(L, 34, 11, CREMA[5])
    for y in (13, 26, 39):                                    # baldas
        rect(L, 3, y, 40, y, ACERO[6])
        rect(L, 3, y + 1, 40, y + 2, ACERO[3])
    for x in (1, 40):                                         # montantes
        rect(L, x, 1, x + 2, 45, ACERO[3])
        rect(L, x, 1, x, 45, ACERO[5])
        for y in range(4, 44, 5):
            px(L, x + 1, y, ACERO[0])
    rect(L, 0, 1, 43, 2, ACERO[4])
    rect(L, 0, 1, 43, 1, ACERO[6])
    return contorno_exterior(L, VACIO)


def caja_militar(rotulo="A7"):
    L = lienzo(24, 23)
    r = [OLIVA[0], OLIVA[1], OLIVA[2], OLIVA[3], OLIVA[4]]
    forma(L, redondo(L, 1, 1, 22, 9, 2), [OLIVA[0], OLIVA[2], OLIVA[3], OLIVA[4], OLIVA[5]], 1)   # tapa
    forma(L, caja(L, 1, 10, 22, 21), r, 1)
    for x in (3, 18):                                          # cantoneras
        rect(L, x, 2, x + 2, 21, ACERO[2])
        rect(L, x, 2, x, 21, ACERO[4])
        px(L, x + 1, 4, ACERO[6]); px(L, x + 1, 19, ACERO[6])
    texto(L, 8, 13, rotulo, CREMA[4])
    rect(L, 10, 9, 13, 11, AMBAR[3])
    px(L, 10, 9, AMBAR[5])
    return contorno_exterior(L, VACIO)


def bidon(r=ROJO):
    L = lienzo(16, 22)
    cuerpo = [r[0], r[1], r[2], r[3], r[4]]
    forma(L, redondo(L, 1, 3, 14, 20, 3), cuerpo, 2)
    forma(L, elipse(L, 8, 4.5, 6.5, 3), [r[0], r[2], r[3], r[4], r[5]], 1)
    for y in (9, 15):
        rect(L, 1, y, 14, y + 1, ACERO[3])
        rect(L, 2, y, 6, y, ACERO[6])
    px(L, 5, 4, CREMA[5]); px(L, 6, 4, CREMA[5])
    rect(L, 10, 3, 11, 4, ACERO[1])
    return L


def lampara():
    L = lienzo(14, 10)
    forma(L, redondo(L, 1, 1, 12, 5, 2), ACERO[:6], 1)
    forma(L, caja(L, 3, 6, 10, 8), [AMBAR[1], AMBAR[3], AMBAR[4], AMBAR[5], CREMA[5]], 1)
    return L


# ============================================================ tecnología SIA (Toriyama)
def terminal(cuadro=0):
    """Terminal SIA: cabeza-cápsula con pantalla redondeada, orejas-dial, antena de bola y patas rechonchas."""
    L = lienzo(34, 44)
    cuerpo = CREMA
    # patas y cuello
    for x in (7, 20):
        forma(L, redondo(L, x, 37, x + 7, 42, 3), SIA[1:7], 1)
    forma(L, poligono(L, [(12, 26), (22, 26), (24, 38), (10, 38)]), SIA[0:6], 2)
    for y in (31, 34):
        rect(L, 12, y, 22, y, SIA[1])
    # antena
    for k in range(7):
        px(L, 25 + k // 3, 8 - k, ACERO[1])
    forma(L, elipse(L, 28, 2.5, 2.3, 2.3), ROJO[0:6], 1)
    px(L, 27, 1, CREMA[5])
    # orejas
    for cx in (3.5, 30.5):
        forma(L, elipse(L, cx, 17, 3, 4.5), SIA[0:6], 1)
        px(L, int(cx) - 1, 15, SIA[6])
    # cabeza
    forma(L, redondo(L, 4, 6, 29, 28, 9), cuerpo, 3)
    # pantalla
    forma(L, redondo(L, 8, 10, 25, 22, 4), [SIA[0], FOSFORO[0], FOSFORO[0], FOSFORO[1], FOSFORO[1]], 1)
    emblema(L, 11, 12, FOSFORO[4], "m")
    if cuadro == 0:
        rect(L, 23, 12, 23, 19, FOSFORO[3])
    else:
        rect(L, 23, 15, 23, 19, FOSFORO[3])
        for y in (13, 17, 21):
            rect(L, 9, y, 10, y, FOSFORO[2])
    rect(L, 10, 11, 14, 11, FOSFORO[3])
    px(L, 9, 12, FOSFORO[5])
    # boca-teclado
    forma(L, redondo(L, 7, 24, 26, 31, 2), ACERO[:6], 1)
    for x in range(10, 20, 2):
        px(L, x, 26, CREMA[4]); px(L, x + 1, 28, CREMA[3])
    forma(L, elipse(L, 23, 27.5, 1.8, 1.8), ROJO[0:6] if cuadro == 0 else AMBAR[0:6], 1, False)
    px(L, 8, 8, CREMA[5]); px(L, 9, 7, CREMA[5]); px(L, 10, 7, CREMA[5])
    return L


def recicladora(cuadro=0):
    """Recicladora de agua SIA M-3: cápsula abombada, ojo de buey con burbujas, cúpula, volante y patas."""
    L = lienzo(58, 66)
    # patas
    for pts in ([(10, 52), (17, 52), (13, 63), (5, 63)], [(40, 52), (47, 52), (52, 63), (44, 63)]):
        forma(L, poligono(L, pts), ACERO[:6], 1)
    for x in (4, 43):
        forma(L, redondo(L, x, 60, x + 11, 64, 2), ACERO[:6], 1)
    # tubo de cobre lateral
    codo = (elipse(L, 8, 30, 8, 11) & ~elipse(L, 9, 30, 3.5, 6.5)) & caja(L, 0, 0, 10, 65)
    forma(L, codo, COBRE, 1)
    forma(L, caja(L, 1, 31, 5, 56), COBRE, 1)
    for y in (42, 54):
        forma(L, caja(L, 0, y, 6, y + 2), HUESO[:6], 1)
    # depósito auxiliar
    forma(L, redondo(L, 45, 23, 55, 47, 5), CREMA, 2)
    forma(L, elipse(L, 50.5, 31, 3.6, 3.6), [VACIO, CREMA[3], CREMA[4], CREMA[5], CREMA[5]], 1)
    px(L, 50, 31, VACIO); px(L, 51, 30, ROJO[3]); px(L, 52, 29, ROJO[3])
    for y in (38, 41, 44):
        rect(L, 48, y, 53, y, SIA[3])
    # cuerpo
    forma(L, redondo(L, 9, 12, 46, 56, 15), CREMA, 4)
    banda = redondo(L, 9, 12, 46, 56, 15) & caja(L, 0, 43, 57, 65)
    forma(L, banda, SIA[1:7], 3, False)
    rect(L, 10, 42, 45, 42, VACIO)
    for x in (14, 21, 34, 41):
        px(L, x, 45, HUESO[5]); px(L, x, 46, SIA[0])
    # cúpula, volante y antena
    forma(L, redondo(L, 18, 5, 37, 15, 7), ACERO, 2)
    rect(L, 20, 14, 35, 15, ACERO[1])
    aro = elipse(L, 27.5, 4, 7, 3.2) & ~elipse(L, 27.5, 4, 4.2, 1.4)
    forma(L, aro, ROJO[0:6], 1)
    rect(L, 27, 3, 28, 7, ROJO[3])
    rect(L, 41, 4, 41, 15, ACERO[1])
    forma(L, elipse(L, 41.5, 3.5, 2.2, 2.2), AMBAR[0:6] if cuadro == 0 else FOSFORO, 1)
    # ojo de buey
    forma(L, elipse(L, 27.5, 28, 12.5, 12.5), CORNISA[0:7], 2)
    vidrio = elipse(L, 27.5, 28, 9, 9)
    pinta(L, dilatar(vidrio) & ~vidrio, VACIO)
    pinta(L, vidrio, AGUA[1])
    ys, xs = malla(L)
    nivel = 26 + np.round(np.sin(xs * .8 + cuadro * 2.1)).astype(int)
    pinta(L, vidrio & (ys >= nivel), AGUA[3])
    pinta(L, vidrio & (ys == nivel), AGUA[5])
    pinta(L, vidrio & (ys >= 33), AGUA[2])
    for bx, by in (((23, 33), (30, 30), (28, 35)), ((23, 30), (31, 33), (27, 29)), ((24, 28), (30, 36), (29, 32)))[cuadro]:
        px(L, bx, by, AGUA[5]); px(L, bx + 1, by, AGUA[4]); px(L, bx, by + 1, AGUA[4])
    for k in range(4):
        px(L, 21 + k, 25 - k, CREMA[5])
    for ang in range(0, 360, 45):
        bx = int(27.5 + 10.8 * np.cos(np.radians(ang + 22)))
        by = int(28 + 10.8 * np.sin(np.radians(ang + 22)))
        px(L, bx, by, HUESO[5])
    # placa
    rect(L, 19, 47, 36, 54, VACIO)
    rect(L, 20, 48, 35, 53, CREMA[4])
    texto(L, 22, 48, "H2O", SIA[2])
    emblema(L, 12, 47, CREMA[4], "p")
    px(L, 13, 20, CREMA[5]); px(L, 14, 18, CREMA[5]); px(L, 15, 17, CREMA[5]); px(L, 16, 16, CREMA[5])
    return L


# ============================================================ protagonista (Toriyama · 24×32)
P = {k: rgb(v) for k, v in {
    "k": "#1a1014", "Y": "#ffe9a0", "A": "#f0b830", "a": "#b87c18", "H": "#7a3c1c", "h": "#46200e", "J": "#b06428",
    "S": "#ffcf9e", "s": "#e8a470", "z": "#b06c48", "W": "#ffffff", "E": "#241a30", "G": "#3a4450", "g": "#7ad8dc",
    "R": "#e4503a", "r": "#982a22", "O": "#9cb454", "o": "#6c8638", "q": "#445624", "B": "#6a3a1c", "b": "#a0622c",
    "M": "#ffd860", "P": "#4a6aa0", "p": "#2c4068", "T": "#b06c34", "t": "#7a4420", "d": "#46240e", "N": "#c0ccd0",
    "n": "#66747e", "V": "#e8d4a4", "v": "#a88c60",
}.items()}

FRENTE = """
.........kkkkkk.........
.......kkAYYYAAkk...k...
......kAYYYAAAAAak..n...
.....kAYYAAAAAAAaak.n...
....kaAkkkkAAkkkkAakn...
....kakGgWGkkGgWGkakn...
...kkkkGggGkkGggGkkkkk..
..khJHkkkkHJHHkkkkHHhk..
..kHJHSSHhSSSSHhSSHJHk..
..kHHsSSkkSSSSkkSSsHHk..
..khHsSSWESSSSWESSsHhk..
...khsSSEESSSSEESSshk...
...kzszzSSSSSSSSzzszk...
....kzsSSSSzzSSSSszk....
.....kzsSSkrrkSSszk.....
....kRRkzzzsszzzkRRk....
...kRRRRrkkkkkkrRRRRk...
..kqoOkrRRRRRRRRrkOoqk..
.kqoOOokOrrRRrrOkoOOoqk.
.kqoOokoOOkRrkOOokoOoqk.
.kqookkoOOokrkOOokkooqk.
.kVVvkkoooqkkqooqkkvVVk.
.kVVvkBBBBBMMBBBBBkvVVk.
..kkk.kBbbBMMBbbBk.kkk..
"""
ESPALDA = """
.........kkkkkk.........
...k...kkAYYYAAkk.......
...n..kAYYYAAAAAak......
...n.kAYYAAAAAAAaak.....
...n.kAAAAAAAAAAAak.....
...nkaGGGGGGGGGGGGak....
...kkkkkkkkkkkkkkkkkk...
..kHJJJHHHHHHHHHHHHHHk..
..kJJJHHHHHhHHHHHHhHHk..
..kJHHHHHHhHHHHHHhHHHk..
..khHHHHHhHHHHHHhHHHhk..
...khHHHhHHHHHHhHHHhk...
...kzhhhHHHhHHhHHhhzk...
....kzkhhhkhhhkhhhkzk...
.....kkkkk.kkk.kkkk.....
....kRRRRkkkkkkRRRRk....
...kRRkkkkkkkkkkkkRRk...
..kqoOkNNNNNNNNNnkOoqk..
.kqoOOkNnnnnnnnnnkOOoqk.
.kqoOokNnkkMMkknnkoOoqk.
.kqookkNnkggggknnkkooqk.
.kVVvkknnnkkkknnnkkvVVk.
.kVVvkBkkkkkkkkkkBkvVVk.
..kkk.kBbbBBBBbbBk.kkk..
"""
PERFIL = """
..........kkkk..........
...k....kkAYYAkk........
...n...kAYYYAAAAk.......
...n..kAYYAAAAAAAk......
...n..kAAAAAAkkkkk......
...n.kaaaaaakGgWGk......
...nkkkkkkkkkGggGkkkk...
...khJHhHJHHhkkkkk......
..khHJHHhJHHHSSSSk......
..kHHJHHHhHHsSSSSk......
..khHHhJHHhzSSSkkk......
...khHHHHhHzsSSWEk......
...khhHHHHzsSSSWEkk.....
....khhHhkzsSSSSSSk.....
.....kkkkkkzsSSkrk......
......kRRRRRzzzk........
...kRRRRRRRRRRRk........
..kRrkkNNkoOOOok........
...k.kNnnkoOOOOok.......
.....kNnnkqoOOook.......
.....kNnnkqoqVVvk.......
.....kkkkkqoqVVvk.......
......kBBBBMkkkk........
......kBbbBBBk..........
"""
PIERNAS_FRENTE = ("""
......kPPPpkkpPPPk......
......kPPppkkppPPk......
......kPpppkkpppPk......
.....kkkkkk..kkkkkk.....
.....kTTTtk..ktTTTk.....
....kTTttdk..kdttTTk....
....kttdddk..kdddttk....
....kkkkkkk..kkkkkkk....
""", """
......kPPPpkkpPPPk......
......kPPppkkpppPk......
......kPpppkkkkkkk......
.....kkkkkk..kTTTk......
.....kTTTtk..ktttdk.....
....kTTttdk..kkkkkk.....
....kttdddk.............
....kkkkkkk.............
""", """
......kPPPpkkpPPPk......
......kPpppkkppPPk......
......kkkkkkkpppPk......
......kTTTk..kkkkkk.....
.....kdtttk..ktTTTk.....
.....kkkkkk..kdttTTk....
.............kdddttk....
.............kkkkkkk....
""")
PIERNAS_PERFIL = ("""
.......kPPPPPk..........
.......kPPPppk..........
.......kPPpppk..........
.......kkkkkkk..........
.......kTTTTtk..........
.......kTTttttkk........
.......kttdddddk........
.......kkkkkkkkk........
""", """
......kPPPPPPk..........
.....kppPkkPPPk.........
....kpppk..kPPPk........
....kkkk....kkkk........
...kttdk....kTTTk.......
...ktddk....kTtttkk.....
...kkkk.....kddddddk....
............kkkkkkkk....
""", """
......kPPPPPPk..........
.....kPPPkkpppk.........
....kPPPk..kpppk........
....kkkk....kkkk........
...kTTtk....kttdk.......
...kTddk....ktdddkk.....
...kkkk.....kddddddk....
............kkkkkkkk....
""")


def protagonista():
    """Cuatro cuadros por dirección: apoyo, paso A, apoyo, paso B. En el apoyo el torso baja 1 px menos."""
    cuadros = {}
    for nombre, torso, piernas in (("abajo", FRENTE, PIERNAS_FRENTE), ("arriba", ESPALDA, PIERNAS_FRENTE),
                                   ("lado", PERFIL, PIERNAS_PERFIL)):
        lista = []
        for paso in (0, 1, 0, 2):
            sube = 1 if paso else 0
            img = lienzo(24, 33)
            patas = ascii_sprite(piernas[paso], P)
            img[25:33] = patas
            cab = ascii_sprite(torso, P)
            zona = img[1 - sube:25 - sube]
            zona[cab[..., 3] > 0] = cab[cab[..., 3] > 0]
            lista.append(img)
        cuadros[nombre] = lista
    return cuadros


# ============================================================ mutante (Toriyama)
def mutante(cuadro=0):
    """Una sola idea de forma: un bulto enorme con una cara demasiado pequeña y un puño demasiado grande.
    cuadro 0 reposo · 1 inspira · 2 amenaza (puño en alto, boca abierta)."""
    L = lienzo(74, 66)
    s = 1 if cuadro == 1 else 0                        # respiración
    piel = CARNE
    oscura = [CARNE[0], CARNE[0], CARNE[1], CARNE[2], CARNE[3]]
    # púas de hueso (detrás del lomo)
    for pts in ([(30, 18), (33, 3), (41, 15)], [(44, 14), (55, 2), (54, 18)], [(56, 19), (70, 13), (62, 28)]):
        forma(L, poligono(L, [(x, y - s) for x, y in pts]), HUESO, 2)
    # patas traseras
    forma(L, redondo(L, 52, 48, 66, 62, 6), oscura, 2)
    forma(L, redondo(L, 28, 52, 40, 63, 5), oscura, 2)
    # lomo
    forma(L, elipse(L, 46, 33 - s, 23, 21 + s), piel, 5)
    # pliegues del lomo
    for cx, cy, r in ((55, 32, 9), (50, 42, 11)):
        arco = elipse(L, cx, cy - s, r, r) & ~elipse(L, cx - 1.6, cy - s - 1.6, r, r)
        pinta(L, arco & elipse(L, 46, 33 - s, 22, 20), CARNE[1])
    # bolsas bioluminiscentes
    for cx, cy, r in ((52, 22, 4.2), (61, 34, 3.2), (43, 17, 2.4)):
        forma(L, elipse(L, cx, cy - s, r, r), BIO[0:6], 1)
        px(L, int(cx - r / 2), int(cy - r / 2 - s), BIO[5])
    # brazo atrofiado con grillete SIA
    forma(L, poligono(L, [(60, 40), (68, 45), (66, 55), (61, 53)]), piel, 2)
    for k in (60, 64, 67):
        forma(L, poligono(L, [(k, 54), (k + 3, 55), (k + 1, 60)]), HUESO, 1)
    forma(L, poligono(L, [(60, 48), (69, 50), (68, 54), (59, 52)]), ACERO, 1)
    px(L, 62, 50, CREMA[5]); px(L, 65, 51, FOSFORO[4])
    # cabeza hundida entre los hombros
    forma(L, elipse(L, 39.5, 40 - s, 15, 15.5), piel, 4)
    # cejas gruesas
    forma(L, poligono(L, [(27, 31 - s), (39, 35 - s), (38, 38 - s), (27, 35 - s)]), oscura, 1)
    forma(L, poligono(L, [(43, 35 - s), (51, 31 - s), (51, 35 - s), (44, 38 - s)]), oscura, 1)
    # ojos desiguales: uno enorme, otro entornado
    forma(L, elipse(L, 33, 39 - s, 4.6, 4.2), [VACIO, AMBAR[3], AMBAR[4], AMBAR[5], CREMA[5]], 1)
    rect(L, 34, 38 - s, 35, 41 - s, VACIO)
    px(L, 31, 37 - s, CREMA[5]); px(L, 32, 37 - s, CREMA[5])
    forma(L, elipse(L, 47, 39 - s, 3, 2.2), [VACIO, AMBAR[3], AMBAR[4], AMBAR[5], CREMA[5]], 1)
    rect(L, 46, 38 - s, 46, 40 - s, VACIO)
    # boca: sonrisa enorme con dientes
    alto = 11 if cuadro == 2 else 7
    y0 = 44 - s
    boca = poligono(L, [(28, y0), (34, y0 + 2), (44, y0 + 2), (51, y0 - 1), (47, y0 + alto), (39, y0 + alto + 2),
                        (31, y0 + alto - 1)])
    pinta(L, dilatar(boca) & ~boca, VACIO)
    pinta(L, boca, ROJO[0])
    if cuadro == 2:
        pinta(L, boca & elipse(L, 40, y0 + alto + 1, 7, 3), ROJO[2])
    for x, h_ in ((30, 3), (34, 4), (38, 3), (42, 4), (46, 3)):
        yy = y0 + (1 if x == 30 else 2) - (1 if x == 46 else 0)
        diente = poligono(L, [(x, yy), (x + 3, yy), (x + 1, yy + h_)]) & boca
        pinta(L, diente, HUESO[4])
        px(L, x, yy, HUESO[5])
    for x in (33, 40, 45):
        colmillo = poligono(L, [(x, y0 + alto), (x + 3, y0 + alto), (x + 1, y0 + alto - 3)]) & boca
        pinta(L, colmillo, HUESO[3])
    # collar roto con placa y cadena
    forma(L, poligono(L, [(29, 54 - s), (40, 57 - s), (50, 53 - s), (50, 56 - s), (40, 60 - s), (29, 57 - s)]), ACERO, 1)
    rect(L, 37, 57 - s, 42, 61 - s, CREMA[3])
    for dx, dy in ((1, 1), (2, 1), (0, 3), (1, 3), (3, 3), (4, 3), (1, 2), (3, 2)):
        px(L, 37 + dx, 57 + dy - s, SIA[1])                    # placa de espécimen SIA
    for y in (62, 64):
        rect(L, 39, y - s, 40, y - s, ACERO[4])
    # puño gigante
    d = -17 if cuadro == 2 else -s
    brazo = poligono(L, [(30, 24 - s), (17, 22 - s), (5, 34 + d), (3, 48 + d), (17, 50 + d), (23, 38 - s)])
    forma(L, brazo, piel, 3)
    puno = elipse(L, 13, 50 + d, 12.5, 10.5)
    forma(L, puno, piel, 4)
    placa = elipse(L, 11, 46 + d, 9, 5.5) & elipse(L, 13, 50 + d, 11.5, 9.5)
    forma(L, placa, HUESO, 2)
    for k in (3, 10, 17):                                      # garras
        forma(L, poligono(L, [(k, 57 + d), (k + 5, 58 + d), (k + 1, 64 + d if cuadro == 2 else min(65, 64 + d))]), HUESO, 1)
    forma(L, elipse(L, 24, 26 - s, 8, 7), piel, 3)          # hombro
    px(L, 20, 22 - s, CARNE[5]); px(L, 21, 22 - s, CARNE[5])
    # sonda SIA clavada
    for k in range(10):
        px(L, 58 + k, 20 - k - s, ACERO[4])
        px(L, 59 + k, 20 - k - s, ACERO[1])
    forma(L, elipse(L, 69, 10 - s, 2.6, 2.6), ROJO[0:6], 1)
    return L


# ============================================================ interfaz (Metal Gear: sobria y funcional)
def interfaz():
    L = lienzo(W, VISIBLE)
    tinta, suave = FOSFORO[4], FOSFORO[2]

    def panel(x0, y0, x1, y1):
        L[y0:y1 + 1, x0:x1 + 1] = (6, 16, 10, 220)
        rect(L, x0, y0, x1, y0, suave)
        rect(L, x0, y1, x1, y1, suave)
        for x, dx in ((x0, 1), (x1, -1)):
            for k in range(3):
                px(L, x, y0 + k, tinta); px(L, x + dx * k, y0, tinta)
                px(L, x, y1 - k, tinta); px(L, x + dx * k, y1, tinta)

    panel(3, 168, 91, 177)
    texto(L, 7, 170, "SECTOR 03 ALMACEN", tinta)
    panel(250, 168, 316, 177)
    texto(L, 254, 170, "RADIO", tinta)
    for i in range(5):
        rect(L, 280 + i * 4, 175 - i, 282 + i * 4, 175, tinta if i < 1 else (28, 106, 46, 255))
    texto(L, 301, 170, "---", suave)
    return L


# ============================================================ montaje
def objetos():
    return {
        "compuerta": [compuerta()], "lector": [lector()], "camara": [camara()], "cartel_sector": [cartel_sector()],
        "estante": [estante()], "caja_a": [caja_militar("A7")], "caja_b": [caja_militar("M3")],
        "bidon_rojo": [bidon(ROJO)], "bidon_verde": [bidon(SIA[0:6])], "lampara": [lampara()],
        "terminal": [terminal(0), terminal(1)], "recicladora": [recicladora(i) for i in range(3)],
        "mutante": [mutante(0), mutante(1)], "mutante_amenaza": [mutante(2)],
    }


# (objeto, x izquierda, y de apoyo, ancho de sombra, fps de animación)
COLOCACION = [
    ("estante", 19, 86, 40, 0), ("cartel_sector", 68, 52, 0, 0), ("lampara", 52, 26, 0, 0),
    ("compuerta", 124, 73, 0, 0), ("lector", 190, 56, 0, 0), ("camara", 106, 23, 0, 0), ("lampara", 215, 25, 0, 0),
    ("terminal", 192, 92, 28, 2), ("recicladora", 231, 86, 50, 4), ("bidon_verde", 92, 82, 15, 0),
    ("caja_a", 22, 134, 24, 0), ("caja_b", 24, 153, 24, 0), ("caja_a", 49, 153, 24, 0),
    ("bidon_rojo", 76, 149, 15, 0), ("bidon_verde", 289, 96, 15, 0),
    ("mutante", 204, 157, 58, 2),
]
HEROE = {"x": 140, "base": 128}
LUCES = [
    {"x": 156, "y": 30, "color": "#f2cf86", "energia": .35, "radio": 80},
    {"x": 59, "y": 32, "color": "#f2cf86", "energia": .4, "radio": 62},
    {"x": 222, "y": 30, "color": "#f2cf86", "energia": .3, "radio": 54},
    {"x": 209, "y": 72, "color": "#86ee8a", "energia": .4, "radio": 36},
    {"x": 259, "y": 56, "color": "#60c0c6", "energia": .35, "radio": 40},
    {"x": 24, "y": 98, "color": "#7fd432", "energia": .35, "radio": 32},
    {"x": 308, "y": 108, "color": "#e4735a", "energia": .4, "radio": 44, "pulso": True},
    {"x": 116, "y": 170, "color": "#9cc4cc", "energia": .25, "radio": 50},
    {"x": 232, "y": 118, "color": "#ffd0b0", "energia": .3, "radio": 46},
]
PARTICULAS = [
    {"tipo": "vapor", "x": 233, "y": 46, "ancho": 3, "alto": 2},
    {"tipo": "goteo", "x": 292, "y": 146, "ancho": 14, "alto": 2},
]


def sombra(img, cx, cy, ancho):
    m = elipse(img, cx, cy, ancho / 2, max(ancho / 8, 2))
    img[m, :3] = (img[m, :3] * .5).astype(np.uint8)


def pegar(img, sp, x, y):
    h, w = sp.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, img.shape[1]), min(y + h, img.shape[0])
    sub = sp[y0 - y:y1 - y, x0 - x:x1 - x]
    zona = img[y0:y1, x0:x1]
    a = sub[..., 3] > 0
    zona[a] = sub[a]


def componer(base, sprites, heroe, con_interfaz=False):
    img = base.copy()
    capas = [(b, sprites[n][0], x, s) for n, x, b, s, _ in COLOCACION]
    capas.append((HEROE["base"], heroe["abajo"][0], HEROE["x"], 18))
    for b, sp, x, s in sorted(capas, key=lambda c: c[0]):
        if s:
            sombra(img, x + sp.shape[1] / 2, b - 1, s)
        pegar(img, sp, x, b - sp.shape[0])
    img = img[:VISIBLE]
    if con_interfaz:
        ui = interfaz()
        a = ui[..., 3] > 0
        img[a] = ui[a]
    return img


def guardar(arr, ruta, esc=1):
    im = Image.fromarray(arr, "RGBA")
    if esc > 1:
        im = im.resize((im.width * esc, im.height * esc), Image.NEAREST)
    im.save(ruta)


def hoja(filas, ruta, esc=6, fondo="#232a27"):
    """Hoja de presentación: una fila por lista de (rótulo, sprite)."""
    margen = 6
    ancho_de = lambda r, s: max(s.shape[1], 4 * len(r))
    anchos = [sum(ancho_de(r, s) + margen for r, s in f) + margen for f in filas]
    altos = [max(s.shape[0] for _, s in f) + 14 for f in filas]
    img = lienzo(max(anchos), sum(altos) + margen)
    img[:] = rgb(fondo)
    y = margen
    for f, alto in zip(filas, altos):
        x = margen
        for rot, s in f:
            pegar(img, s, x, y + alto - 14 - s.shape[0])
            texto(img, x, y + alto - 11, rot, CREMA[3])
            x += ancho_de(rot, s) + margen
        y += alto
    guardar(img, ruta, esc)


def animaciones(sprites, heroe, ruta, esc=5):
    """GIF con todos los ciclos animados, lado a lado, a su velocidad en el juego."""
    pistas = [(heroe["abajo"], 8), (heroe["arriba"], 8), (heroe["lado"], 8),
              ([c[:, ::-1] for c in heroe["lado"]], 8), (sprites["mutante"], 2),
              (sprites["mutante"][:1] + sprites["mutante_amenaza"], 1), (sprites["terminal"], 2),
              (sprites["recicladora"], 4)]
    alto = max(c[0].shape[0] for c, _ in pistas) + 8
    ancho = sum(c[0].shape[1] + 8 for c, _ in pistas) + 8
    cuadros = []
    for t in range(24):                                      # 3 s a 8 fps
        img = lienzo(ancho, alto)
        img[:] = rgb("#232a27")
        x = 8
        for lista, fps in pistas:
            sp = lista[(t * fps // 8) % len(lista)]
            pegar(img, sp, x, alto - 4 - sp.shape[0])
            x += sp.shape[1] + 8
        cuadros.append(Image.fromarray(img, "RGBA").convert("RGB").resize((ancho * esc, alto * esc), Image.NEAREST))
    cuadros[0].save(ruta, save_all=True, append_images=cuadros[1:], duration=125, loop=0)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    DOC.mkdir(parents=True, exist_ok=True)
    base, tags = pintar_sala()
    atlas, celdas, etq, cols = cortar(base, tags)
    guardar(atlas, OUT / "tiles_almacen.png")
    sprites = objetos()
    heroe = protagonista()
    for nombre, cuadros in sprites.items():
        for i, c in enumerate(cuadros):
            guardar(c, OUT / f"{nombre}_{i}.png")
    for d, cuadros in heroe.items():
        for i, c in enumerate(cuadros):
            guardar(c, OUT / f"ingeniero_{d}_{i}.png")
    guardar(interfaz(), OUT / "interfaz.png")
    datos = {
        "mosaico": T, "atlas_columnas": cols, "num_mosaicos": len(etq), "etiquetas": etq, "celdas": celdas,
        "objetos": [{"img": n, "cuadros": len(sprites[n]), "fps": fps, "x": x, "y": b - sprites[n][0].shape[0],
                     "base": b, "sombra": s} for n, x, b, s, fps in COLOCACION],
        "heroe": HEROE, "luces": LUCES, "particulas": PARTICULAS,
    }
    (OUT / "almacen.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    guardar(componer(base, sprites, heroe), DOC / "almacen_sin_luz.png", 4)
    guardar(base[:VISIBLE], DOC / "solo_mosaicos.png", 4)
    hoja([[(r if i == 0 else f"PASO {i}", c) for i, c in enumerate(heroe[d])] for d, r in (("abajo", "FRENTE"), ("arriba", "ATRAS"),
                                                                         ("lado", "LADO"))],
         DOC / "protagonista.png", 6)
    hoja([[("REPOSO", mutante(0)), ("INSPIRA", mutante(1)), ("AMENAZA", mutante(2))]], DOC / "mutante.png", 6)
    hoja([[("TERMINAL SIA", terminal(0)), ("PARPADEO", terminal(1)), ("RECICLADORA M-3", recicladora(0)),
           ("BURBUJEO", recicladora(1)), ("COMPUERTA 03", compuerta()), ("ABRE", compuerta(12))]], DOC / "tecnologia.png", 5)
    hoja_atlas(atlas, etq, cols).save(DOC / "atlas.png")
    hoja([[(r, sprites[n][0]) for n, r in (("estante", "ESTANTE"), ("cartel_sector", "CARTEL"), ("caja_a", "CAJA A7"),
                                           ("caja_b", "CAJA M3"), ("bidon_rojo", "BIDON"), ("bidon_verde", "BIDON"))],
          [(r, sprites[n][0]) for n, r in (("lector", "LECTOR"), ("camara", "CAMARA"), ("lampara", "LAMPARA"))]],
         DOC / "objetos.png", 5)
    animaciones(sprites, heroe, DOC / "animaciones.gif")
    print(f"mosaicos únicos: {len(etq)} de {MW * MH} · objetos: {len(sprites)}")


if __name__ == "__main__":
    main()
