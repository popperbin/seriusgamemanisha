"""ART-COR-01 · Muestra de calibración: mosaicos y sprites originales del almacén en vista JRPG 3/4.

Todo es pixel art dibujado por código con la paleta del manual (docs/direccion-artistica.md §3), sin filtros
sobre renders. Mosaico de 16×16; resolución base 320×180 ampliada ×4 en Godot (1280×720).
Uso: python tools/arte/pixel_almacen.py   → escribe assets/muestra_3_4/*.png
"""
import random
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "assets" / "muestra_3_4"
T = 16

# Paleta del manual (+ tonos intermedios derivados para rampas de 3–4 pasos).
P = {
    ".": None,
    "K": "#171D1A",  # negro de interfaz: contorno
    "C": "#252A25",  # carbón
    "c": "#33392f",  # carbón claro (sombra media)
    "I": "#41464A",  # hierro ennegrecido
    "S": "#697A73",  # acero gris verdoso
    "s": "#8a9a90",  # acero luz
    "d": "#5d5f55",  # hormigón sombra
    "H": "#85867A",  # hormigón húmedo
    "h": "#a09c86",  # hormigón medio
    "A": "#BBA982",  # arena / hormigón iluminado
    "a": "#d2c29c",  # arena luz
    "O": "#646E48",  # oliva
    "o": "#7d8a5a",  # oliva luz
    "D": "#29362C",  # verde profundo SIA
    "G": "#526B42",  # verde corporativo SIA
    "g": "#6b8756",  # verde corporativo luz
    "T": "#A1BF82",  # verde terminal
    "t": "#d3e8b8",  # terminal brillo
    "R": "#D6CBB0",  # crema
    "M": "#EAE7DA",  # marfil
    "X": "#956449",  # óxido
    "x": "#6e4632",  # óxido oscuro
    "U": "#A66A45",  # cobre
    "u": "#c98d62",  # cobre luz
    "L": "#A68B50",  # latón
    "l": "#cbb06e",  # latón luz
    "B": "#D7A34D",  # ámbar
    "b": "#f2cf86",  # ámbar luz
    "Z": "#6797A4",  # azul técnico
    "z": "#9cc4cc",  # azul luz
    "E": "#B7493D",  # rojo emergencia
    "e": "#7a2f28",  # rojo oscuro
    "W": "#F0EBDD",  # blanco de interfaz
    "p": "#c49a72",  # piel
    "q": "#9a7255",  # piel sombra
    "n": "#4b4f45",  # pantalón
}
RGB = {k: (None if v is None else tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) + (255,)) for k, v in P.items()}


def lienzo(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def pon(im, x, y, k):
    if 0 <= x < im.width and 0 <= y < im.height and RGB[k]:
        im.putpixel((x, y), RGB[k])


def rect(im, x0, y0, x1, y1, k):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            pon(im, x, y, k)


def dibujo(filas, contorno=False):
    """Sprite desde texto: una letra de la paleta por píxel."""
    h, w = len(filas), max(len(f) for f in filas)
    im = lienzo(w, h)
    for y, f in enumerate(filas):
        for x, k in enumerate(f):
            pon(im, x, y, k)
    return perfilar(im) if contorno else im


def perfilar(im):
    """Contorno de 1 px en negro de interfaz alrededor de lo opaco."""
    out = im.copy()
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y))[3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < im.width and 0 <= ny < im.height and im.getpixel((nx, ny))[3]:
                    out.putpixel((x, y), RGB["K"])
                    break
    return out


# ---------------------------------------------------------------- mosaicos de suelo
def suelo(r, variante):
    im = lienzo(T, T)
    rect(im, 0, 0, T - 1, T - 1, "H")
    for _ in range(14):                                   # grano del hormigón
        pon(im, r.randrange(T), r.randrange(T), r.choice("hhd"))
    rect(im, 0, T - 1, T - 1, T - 1, "d")                  # junta de losa (abajo y derecha)
    rect(im, T - 1, 0, T - 1, T - 1, "d")
    rect(im, 0, 0, T - 2, 0, "h")                          # bisel iluminado
    if variante == "grieta":
        x, y = 3, 2
        for _ in range(12):
            pon(im, x, y, "c")
            x, y = x + r.choice((0, 1, 1)), y + 1
    elif variante == "humedad":
        for y in range(T):
            for x in range(T):
                if (x - 8) ** 2 / 40 + (y - 9) ** 2 / 22 < 1 and r.random() < 0.85:
                    pon(im, x, y, "d")
        for _ in range(5):
            pon(im, r.randrange(4, 12), r.randrange(5, 13), "O")
    elif variante == "charco":
        for y in range(T):
            for x in range(T):
                v = (x - 8) ** 2 / 34 + (y - 8) ** 2 / 14
                if v < 1:
                    pon(im, x, y, "Z" if v > 0.35 else "c")
        rect(im, 5, 6, 8, 6, "z")
    elif variante == "musgo":
        for _ in range(26):
            x, y = r.randrange(T), r.randrange(10, T)
            pon(im, x, y, r.choice("OOoG"))
    elif variante == "peligro":
        for y in range(T):
            for x in range(T):
                if 4 <= y <= 11:
                    pon(im, x, y, "B" if ((x + y) // 3) % 2 == 0 else "C")
        rect(im, 0, 4, T - 1, 4, "b")
    elif variante == "rejilla":
        rect(im, 2, 2, 13, 13, "C")
        for x in range(3, 13, 2):
            rect(im, x, 3, x, 12, "I")
        rect(im, 2, 2, 13, 2, "S")
    elif variante == "linea":                              # línea de paso pintada (SIA)
        rect(im, 0, 6, T - 1, 9, "G")
        rect(im, 0, 6, T - 1, 6, "g")
    return im


# ---------------------------------------------------------------- muros 3/4
def muro_cara(r, fila, variante="liso"):
    """Cara frontal del muro: fila 0 arriba (bajo la cornisa) … fila 2 abajo con zócalo SIA."""
    im = lienzo(T, T)
    tonos = ["A", "h", "H"]                                # degradado vertical: luz arriba
    rect(im, 0, 0, T - 1, T - 1, tonos[fila])
    for y in range(T):                                     # tablas del encofrado
        if (y + fila * T) % 5 == 0:
            rect(im, 0, y, T - 1, y, "d" if fila else "h")
    for _ in range(8):
        pon(im, r.randrange(T), r.randrange(T), r.choice("dhH"))
    rect(im, T - 1, 0, T - 1, T - 1, "d")                  # junta de módulo
    if fila == 2:                                          # zócalo pintado verde SIA con filete crema
        rect(im, 0, 5, T - 1, T - 1, "G")
        rect(im, 0, 5, T - 1, 5, "R")
        rect(im, 0, 13, T - 1, T - 1, "D")
        for _ in range(5):                                 # desconchado
            x, y = r.randrange(T), r.randrange(7, 12)
            pon(im, x, y, "H")
    if variante == "chorreon":
        x = r.randrange(4, 12)
        for y in range(T):
            if r.random() < 0.8:
                pon(im, x, y, "X" if fila < 2 else "x")
            if r.random() < 0.3:
                pon(im, x + 1, y, "x")
    elif variante == "musgo":
        for _ in range(22):
            pon(im, r.randrange(T), r.randrange(8, T), r.choice("OoG"))
    return im


def muro_cornisa():
    """Remate del muro visto desde arriba: masa de hormigón con canto iluminado."""
    im = lienzo(T, T)
    rect(im, 0, 0, T - 1, T - 1, "c")
    rect(im, 0, 10, T - 1, 13, "h")
    rect(im, 0, 10, T - 1, 10, "a")
    rect(im, 0, 14, T - 1, T - 1, "d")
    return im


def muro_lado(izquierda):
    """Grosor del muro lateral visto desde arriba."""
    im = lienzo(T, T)
    rect(im, 0, 0, T - 1, T - 1, "c")
    x = T - 4 if izquierda else 0
    rect(im, x, 0, x + 3, T - 1, "h")
    rect(im, x + (3 if izquierda else 0), 0, x + (3 if izquierda else 0), T - 1, "a" if izquierda else "d")
    return im


def vacio():
    im = lienzo(T, T)
    rect(im, 0, 0, T - 1, T - 1, "K")
    return im


def sombra_muro():
    """Suelo al pie del muro: franja de sombra proyectada."""
    im = suelo(random.Random(9), "")
    for y in range(5):
        for x in range(T):
            if y < 3 or (x + y) % 2 == 0:
                pon(im, x, y, "d")
    return im


# ---------------------------------------------------------------- objetos (sprites)
def pilar():
    """Pilastra brutalista de 1×4 mosaicos que sobresale del muro (ménsula arriba, sombra a la derecha)."""
    im = lienzo(T, T * 4)
    rect(im, 1, 0, 14, 7, "c")          # remate visto desde arriba
    rect(im, 1, 6, 14, 7, "a")
    rect(im, 0, 8, 15, 11, "h")         # ménsula escalonada
    rect(im, 0, 8, 15, 8, "a")
    rect(im, 2, 12, 13, 63, "A")        # fuste
    rect(im, 11, 12, 13, 63, "h")       # cara en sombra
    rect(im, 2, 12, 2, 63, "a")
    for y in range(16, 60, 5):
        rect(im, 3, y, 10, y, "h")
    rect(im, 2, 52, 13, 63, "G")        # pintura SIA abajo
    rect(im, 2, 52, 13, 52, "R")
    rect(im, 4, 30, 9, 33, "M")          # placa de código
    rect(im, 5, 31, 8, 32, "C")
    return perfilar(im)


def puerta():
    """Compuerta blindada entreabierta (3×3 mosaicos) con franjas de peligro y rótulo."""
    im = lienzo(T * 3, T * 3)
    rect(im, 0, 0, 47, 47, "d")
    rect(im, 2, 2, 45, 9, "D")           # rótulo SIA sobre el dintel
    rect(im, 2, 2, 45, 2, "G")
    for x in range(6, 42, 3):
        pon(im, x, 5, "M"); pon(im, x + 1, 5, "M"); pon(im, x, 6, "M")
    rect(im, 4, 11, 43, 47, "I")         # marco
    rect(im, 7, 13, 40, 47, "K")         # hueco oscuro
    rect(im, 7, 13, 30, 47, "S")         # hoja corrida
    rect(im, 7, 13, 30, 13, "s")
    for y in (20, 30, 40):
        rect(im, 9, y, 28, y + 1, "I")
        for x in range(10, 28, 4):
            pon(im, x, y, "s")
    for y in range(13, 48):              # canto con franjas
        pon(im, 30, y, "B" if (y // 3) % 2 else "C")
        pon(im, 29, y, "B" if (y // 3) % 2 else "C")
    rect(im, 31, 13, 40, 47, "C")        # interior en penumbra, luz de pasillo
    rect(im, 33, 40, 40, 47, "c")
    for side in (0, 44):                 # jambas con franjas
        for y in range(11, 48):
            rect(im, side, y, side + 3, y, "B" if (y // 4) % 2 else "C")
    return perfilar(im)


def estanteria(r):
    """Estantería metálica 2×3 mosaicos con cajas etiquetadas de raciones y agua."""
    w, h = T * 2, T * 3
    im = lienzo(w, h)
    for x in (1, w - 3):
        rect(im, x, 2, x + 1, h - 1, "I")
        rect(im, x, 2, x, h - 1, "S")
    for y in (14, 28, 42):
        rect(im, 1, y, w - 2, y + 1, "I")
        rect(im, 1, y, w - 2, y, "s")
        x = 4
        while x < w - 6:
            bw = r.choice((6, 7, 8))
            bh = r.choice((7, 8, 9))
            tipo = r.choice(("caja", "caja", "agua", "sia"))
            c1, c2, et = {"caja": ("X", "x", "R"), "agua": ("Z", "c", "M"), "sia": ("G", "D", "R")}[tipo]
            rect(im, x, y - bh, x + bw - 1, y - 1, c1)
            rect(im, x, y - bh, x + bw - 1, y - bh, "l" if tipo == "caja" else "s")
            rect(im, x + bw - 1, y - bh, x + bw - 1, y - 1, c2)
            rect(im, x + 2, y - bh + 3, x + bw - 3, y - bh + 4, et)
            x += bw + 1
    rect(im, 1, 0, w - 2, 1, "c")       # parte superior
    return perfilar(im)


def cajas(r, n=3):
    """Pila de cajas SIA sobre palé (2×2 mosaicos)."""
    im = lienzo(T * 2, T * 2)
    rect(im, 1, 26, 30, 30, "x")         # palé
    rect(im, 1, 26, 30, 26, "U")
    for x in (3, 14, 26):
        rect(im, x, 28, x + 2, 30, "C")
    pos = [(2, 14, 13, 12), (16, 14, 13, 12), (8, 3, 13, 11)][:n]
    for i, (x, y, bw, bh) in enumerate(pos):
        c1, c2 = (("X", "x"), ("G", "D"), ("L", "x"))[i % 3]
        rect(im, x, y, x + bw - 1, y + bh - 1, c1)
        rect(im, x, y, x + bw - 1, y + 2, "l" if c1 != "G" else "g")      # tapa iluminada
        rect(im, x + bw - 2, y, x + bw - 1, y + bh - 1, c2)
        rect(im, x + 3, y + 6, x + bw - 5, y + 7, "R")                   # etiqueta
        pon(im, x + 2, y + 4, "K")
    return perfilar(im)


def terminal():
    """Terminal de asistencia SIA (1×2 mosaicos): pantalla verde, teclado y remates de latón."""
    return dibujo([
        "...KKKKKKKKKK...",
        "..KLlllllllllK..",
        "..KGgggggggggK..",
        "..KGKKKKKKKKgK..",
        "..KGKTTTTTTKgK..",
        "..KGKTtTTTTKgK..",
        "..KGKTTTtTTKgK..",
        "..KGKtTTTTTKgK..",
        "..KGKTTTTtTKgK..",
        "..KGKKKKKKKKgK..",
        "..KGGGGGGGGGGK..",
        "..KDDRRRRRRDDK..",
        ".KLLLLLLLLLLLLK.",
        ".KIsIsIsIsIsIIK.",
        ".KIIsIsIsIsIsIK.",
        ".KKKKKKKKKKKKKK.",
        "...KGGGGGGGGK...",
        "...KGgGGGGGDK...",
        "...KGgGBBGGDK...",
        "...KGgGbBGGDK...",
        "...KGgGGGGGDK...",
        "...KGgGRRRGDK...",
        "...KGgGRRRGDK...",
        "...KGgGGGGGDK...",
        "...KGgGGGGGDK...",
        "...KGgGGGGGDK...",
        "...KGgGGGGGDK...",
        "...KDDDDDDDDK...",
        "..KIIIIIIIIIIK..",
        "..KISSSSSSSSIK..",
        "..KKKKKKKKKKKK..",
        "................",
    ])


def tuberia_tramo():
    """Tubería de cobre horizontal pegada al muro (1 mosaico) con brida."""
    im = lienzo(T, T)
    rect(im, 0, 5, T - 1, 10, "U")
    rect(im, 0, 5, T - 1, 6, "u")
    rect(im, 0, 10, T - 1, 10, "x")
    rect(im, 12, 3, 14, 12, "L")
    rect(im, 12, 3, 12, 12, "l")
    rect(im, 0, 11, T - 1, 12, "d")      # sombra sobre el muro
    return im


def valvula():
    """Volante de válvula rojo y manómetro de latón (1×2 mosaicos)."""
    return dibujo([
        "....KKKKKK......",
        "...KLlllllK.....",
        "..KLMMMMMMLK....",
        "..KLMMKMMMLK....",
        "..KLMMMKMMLK....",
        "..KLMMMMEMLK....",
        "...KLLLLLLK.....",
        "....KKUUKK......",
        "......UU........",
        "..KKKKUUKKKK....",
        ".KEEEEUUEEEEK...",
        ".KE.KKUUKK.EK...",
        ".KE.KUuUUK.EK...",
        ".KE.KKUUKK.EK...",
        ".KEEEEUUEEEEK...",
        "..KKKKUUKKKK....",
        "......UU........",
        "......UU........",
        "....KKUUKK......",
        "....KLllLK......",
        "....KKKKKK......",
    ])


def lampara():
    """Lámpara de jaula ámbar de pared."""
    return dibujo([
        "..KKKK..",
        ".KIIIIK.",
        "KIbbbbIK",
        "KbWbbWbK",
        "KIbBBbIK",
        ".KIBBIK.",
        "..KKKK..",
    ])


def cartel_p08():
    """Cartel de propaganda SIA P08 (2×2 mosaicos): papel crema, banda verde, emblema de tres nodos."""
    im = lienzo(T * 2, T * 2)
    rect(im, 2, 1, 29, 30, "R")
    rect(im, 2, 1, 29, 8, "G")
    rect(im, 2, 1, 29, 1, "g")
    for x, y in ((8, 4), (12, 4), (10, 7)):            # emblema: tres nodos
        rect(im, x - 1, y - 1, x, y, "M")
    rect(im, 15, 3, 26, 3, "M"); rect(im, 15, 5, 23, 5, "M")
    for y in (12, 15, 18):                              # lema en bloques
        rect(im, 5, y, 26 - (y % 5) * 2, y + 1, "D")
    rect(im, 5, 23, 15, 26, "B")                        # sello P08
    rect(im, 6, 24, 14, 25, "C")
    for y in range(20, 31):                             # esquina despegada y humedad
        if y % 2:
            pon(im, 29, y, "h")
    rect(im, 24, 26, 29, 30, "h")
    rect(im, 2, 28, 12, 30, "X")
    return perfilar(im)


def enredadera(r, alto=3):
    """Vegetación húmeda que cuelga del muro."""
    im = lienzo(T, T * alto)
    x = 8
    for y in range(T * alto - 4):
        x = max(2, min(13, x + r.choice((-1, 0, 0, 1))))
        pon(im, x, y, "O")
        if r.random() < 0.45:
            pon(im, x + r.choice((-1, 1)), y, r.choice("oG"))
        if r.random() < 0.15:
            rect(im, x - 1, y, x + 1, y + 1, "o")
    return perfilar(im)


def helecho(r):
    im = lienzo(T, T)
    for a in range(7):
        x, y = 8, 14
        dx = (a - 3) * 0.5
        for k in range(6 + r.randrange(3)):
            pon(im, int(x), int(y), "o" if k > 3 else "O")
            x += dx; y -= 1.2
    return perfilar(im)


def escombros(r):
    im = lienzo(T, T)
    for _ in range(5):
        x, y = r.randrange(2, 13), r.randrange(8, 14)
        rect(im, x, y, x + r.randrange(1, 3), y + 1, r.choice("hHd"))
        pon(im, x, y, "A")
    return perfilar(im)


def deposito():
    """Depósito de presión de hierro con bandas de latón (2×3 mosaicos)."""
    im = lienzo(T * 2, T * 3)
    for y in range(4, 44):
        for x in range(4, 28):
            k = "s" if x < 9 else "S" if x < 20 else "I"
            pon(im, x, y, k)
    for y in (12, 30):
        rect(im, 4, y, 27, y + 2, "L")
        rect(im, 4, y, 8, y + 2, "l")
    rect(im, 6, 0, 25, 4, "S")
    rect(im, 8, 0, 23, 1, "s")
    rect(im, 12, 18, 19, 24, "M")                        # placa
    rect(im, 13, 20, 18, 20, "C")
    rect(im, 6, 44, 25, 47, "C")
    for y in range(32, 44):
        if y % 3 == 0:
            pon(im, 22, y, "X")
    return perfilar(im)


# ---------------------------------------------------------------- personaje y criatura
def ingeniero():
    """Protagonista (16×24): casco oliva, gafas ámbar, chaqueta SIA y radio a la espalda con antena."""
    im = dibujo([
        "......KKKK...B..",
        "....KKoOOOKK.I..",
        "...KooOOOOOOKI..",
        "...KOOOOOOOOKI..",
        "...KKbBKKBbKKI..",
        "....KppppppK.I..",
        "....KpqppqpK.I..",
        ".....KppppK.KIK.",
        "...KKGGGGGGKKIK.",
        "..KgGGDIIDGGGKK.",
        "..KgGDGIIGDGGK..",
        ".KpKgGGIIGGGKpK.",
        ".KpKgGGGGGGGKpK.",
        "..KKIIIBIIIIKK..",
        "...KnnnnnnnnK...",
        "...KnncKKcnnK...",
        "...KnnK..KnnK...",
        "...KncK..KcnK...",
        "...KncK..KcnK...",
        "...KIIK..KIIK...",
        "..KIIIK..KIIIK..",
        "..KKKKK..KKKKK..",
        "................",
        "................",
    ])
    return im


def mutante():
    """Criatura de contención (32×32): encorvada, piel oliva y óxido con costras, ojos verde terminal.
    Misma resolución, contorno y paleta que el resto (no foto ni terror orgánico detallado)."""
    im = lienzo(32, 32)
    import math
    for y in range(32):
        for x in range(32):
            # espalda jorobada + cabeza baja a la izquierda + brazos largos
            espalda = ((x - 17) / 11) ** 2 + ((y - 15) / 10) ** 2 < 1
            cabeza = ((x - 8) / 5) ** 2 + ((y - 17) / 4.5) ** 2 < 1
            brazo_i = 4 <= x <= 7 and 18 <= y <= 29
            brazo_d = 24 <= x <= 27 and 17 <= y <= 29
            piernas = (11 <= x <= 14 or 19 <= x <= 22) and 22 <= y <= 29
            if not (espalda or cabeza or brazo_i or brazo_d or piernas):
                continue
            luz = (31 - x) * 0.4 + (31 - y) * 0.6 + (6 if espalda and y < 12 else 0)
            k = "o" if luz > 26 else "O" if luz > 19 else "X" if luz > 13 else "x"
            if cabeza:
                k = "O" if x < 9 else "X"
            pon(im, x, y, k)
    for x, y in ((14, 7), (19, 6), (23, 9), (12, 10), (21, 12)):   # costras / hongos óxido
        rect(im, x, y, x + 1, y + 1, "U"); pon(im, x, y, "u")
    pon(im, 6, 16, "t"); pon(im, 9, 16, "t"); pon(im, 6, 17, "T"); pon(im, 9, 17, "T")  # ojos
    rect(im, 6, 19, 10, 19, "K")                                    # boca
    for x in (6, 8, 10):
        pon(im, x, 20, "M")
    for x in (4, 6, 24, 26):                                        # garras
        pon(im, x, 30, "M")
    rect(im, 11, 30, 14, 30, "x"); rect(im, 19, 30, 22, 30, "x")
    return perfilar(im)


def senal(texto_px):
    """Placa de sector (2×1 mosaicos): verde SIA con marcas claras."""
    im = lienzo(T * 2, 10)
    rect(im, 1, 1, 30, 8, "G")
    rect(im, 1, 1, 30, 1, "g")
    x = 4
    for ancho in texto_px:
        rect(im, x, 4, x + ancho - 1, 5, "M")
        x += ancho + 2
    return perfilar(im)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    r = random.Random(3)
    # Atlas de mosaicos (8 columnas): fila 0 suelos, fila 1 muro (cornisa, caras), fila 2 variantes de muro.
    atlas = lienzo(T * 8, T * 3)
    fila0 = [suelo(random.Random(i), v) for i, v in enumerate(
        ["", "", "grieta", "humedad", "charco", "musgo", "peligro", "rejilla"])]
    fila1 = [muro_cornisa(), muro_cara(r, 0), muro_cara(r, 1), muro_cara(r, 2), muro_lado(True), muro_lado(False),
             vacio(), sombra_muro()]
    fila2 = [muro_cara(r, 0, "chorreon"), muro_cara(r, 1, "chorreon"), muro_cara(r, 2, "chorreon"),
             muro_cara(r, 1, "musgo"), muro_cara(r, 2, "musgo"), suelo(random.Random(20), "linea"),
             tuberia_tramo(), suelo(random.Random(21), "")]
    for fy, fila in enumerate((fila0, fila1, fila2)):
        for fx, t in enumerate(fila):
            atlas.alpha_composite(t, (fx * T, fy * T))
    atlas.save(OUT / "tiles_almacen.png")

    sprites = {
        "pilar": pilar(), "puerta": puerta(), "estanteria_a": estanteria(random.Random(5)),
        "estanteria_b": estanteria(random.Random(8)), "cajas": cajas(random.Random(2)), "cajas_2": cajas(random.Random(4), 2),
        "terminal": terminal(), "valvula": valvula(), "lampara": lampara(), "cartel_p08": cartel_p08(),
        "enredadera": enredadera(random.Random(6)), "enredadera_corta": enredadera(random.Random(7), 2),
        "helecho": helecho(random.Random(1)), "escombros": escombros(random.Random(11)), "deposito": deposito(),
        "ingeniero": ingeniero(), "mutante": mutante(), "senal_a": senal((3, 5, 2, 6)), "senal_b": senal((4, 3, 6)),
    }
    for nombre, im in sprites.items():
        im.save(OUT / f"{nombre}.png")
    print("muestra 3/4 escrita en", OUT, "·", len(sprites), "sprites + atlas")


if __name__ == "__main__":
    main()
