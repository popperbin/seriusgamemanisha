"""ART-COR-01 · Compone la muestra del almacén 3/4 con los mosaicos y sprites de pixel_almacen.py.

Rejilla 20×11 mosaicos de 16 px (320×180), luz por capas al estilo HD-2D (sombra ambiente, charcos de luz
ámbar, viñeta y polvo) y ampliación ×4 a 1280×720. También genera la comparación con el PR #7.
Uso: python tools/arte/pixel_almacen.py && python tools/arte/componer_almacen.py
"""
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
SRC = RAIZ / "assets" / "muestra_3_4"
DOC = RAIZ / "docs" / "referencias-visuales" / "art-cor-01"
T, W, H = 16, 320, 180

# Mapa: una letra por mosaico. Atlas tiles_almacen.png = 8 columnas × 3 filas (ver pixel_almacen.main).
LEYENDA = {
    "_": (0, 0), ",": (1, 0), "/": (2, 0), "~": (3, 0), "o": (4, 0), "m": (5, 0), "=": (6, 0), "#": (7, 0),
    "^": (0, 1), "1": (1, 1), "2": (2, 1), "3": (3, 1), "[": (4, 1), "]": (5, 1), " ": (6, 1), "s": (7, 1),
    "a": (0, 2), "b": (1, 2), "c": (2, 2), "B": (3, 2), "C": (4, 2), "-": (5, 2), "p": (6, 2), ".": (7, 2),
}
MAPA = [
    "[^^^^^^^^^^^^^^^^^^]",
    "[1111a111111111a111]",
    "[2b222B22222222b222]",
    "[33c33C333333333c33]",
    "[sssssssssssssssss]]",
    "[_,_~__,_._,__,_/_,]",
    "[,-----------------]",
    "[_,_/,_,_.__,o_,__,]",
    "[,_._,=,=,=_,_~_,._]",
    "[_~_,__,_#,_,__,_,_]",
    "[,_,._/_,_,_._,_m,_]",
    "[_,_,_,_,_,_,_,_,_,]",
]


def cargar(n):
    return Image.open(SRC / f"{n}.png").convert("RGBA")


def componer():
    atlas = cargar("tiles_almacen")
    base = Image.new("RGBA", (W, H), (23, 29, 26, 255))
    for fy, fila in enumerate(MAPA):
        for fx, ch in enumerate(fila):
            cx, cy = LEYENDA[ch]
            base.alpha_composite(atlas.crop((cx * T, cy * T, cx * T + T, cy * T + T)), (fx * T, fy * T))

    # Objetos de pared (orden: de atrás hacia delante). Coordenadas = esquina superior izquierda en px.
    pared = [
        (None, None), ("puerta", (136, 16)), ("pilar", (64, 0)), ("pilar", (240, 0)),
        ("cartel_p08", (96, 22)), ("senal_a", (136, 8)), ("lampara", (82, 26)), ("lampara", (226, 26)),
        ("valvula", (196, 32)), ("enredadera", (26, 14)), ("enredadera_corta", (276, 16)),
        ("estanteria_a", (18, 26)), ("estanteria_b", (258, 26)), ("deposito", (208, 30)),
    ]
    atl_tubo = atlas.crop((6 * T, 2 * T, 7 * T, 3 * T))
    for x in range(16, 304, T):                                    # tubería de cobre corrida a media pared
        if not 128 <= x < 184:
            base.alpha_composite(atl_tubo, (x, 18))
    for nombre, pos in pared[1:]:
        base.alpha_composite(cargar(nombre), pos)

    # Suelo: objetos ordenados por su línea de apoyo (y + alto) para la oclusión correcta.
    suelo = [
        ("cajas", (48, 70)), ("cajas_2", (78, 120)), ("terminal", (118, 50)), ("escombros", (222, 92)),
        ("helecho", (20, 80)), ("helecho", (290, 140)), ("escombros", (40, 150)), ("cajas", (250, 112)),
        ("ingeniero", (160, 104)), ("mutante", (186, 52)),
    ]
    for nombre, (x, y) in sorted(suelo, key=lambda o: o[1][1] + cargar(o[0]).height):
        im = cargar(nombre)
        sombra = Image.new("RGBA", (im.width, 4), (0, 0, 0, 0))  # sombra de contacto elíptica
        for sx in range(im.width):
            d = abs(sx - im.width / 2) / (im.width / 2)
            if d < 0.9:
                for sy in range(4):
                    sombra.putpixel((sx, sy), (10, 14, 12, int(110 * (1 - d) * (1 - sy / 4))))
        base.alpha_composite(sombra, (x, y + im.height - 3))
        base.alpha_composite(im, (x, y))
    return base


def iluminar(base):
    """Luz HD-2D: ambiente frío y oscuro, pozos de luz ámbar con caída suave, rayo de la puerta y viñeta."""
    amb = Image.new("RGB", (W, H), (92, 98, 104))                   # multiplicador ambiente (penumbra)
    luz = Image.new("RGB", (W, H), (0, 0, 0))
    fuentes = [((86, 30), 70, (215, 163, 77)), ((230, 30), 70, (215, 163, 77)),
               ((158, 60), 46, (110, 170, 120)),                    # pantalla de la terminal SIA
               ((152, 40), 60, (180, 190, 170))]                    # luz del pasillo tras la compuerta
    px = luz.load()
    pa = amb.load()
    for y in range(H):
        for x in range(W):
            r = g = b = 0.0
            for (fx, fy), rad, (cr, cg, cb) in fuentes:
                d = ((x - fx) ** 2 + ((y - fy) * 1.4) ** 2) ** 0.5 / rad
                if d < 1:
                    k = (1 - d) ** 2
                    r += cr * k; g += cg * k; b += cb * k
            v = 1 - 0.55 * (((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) ** 1.2   # viñeta
            ar, ag, ab = pa[x, y]
            pa[x, y] = (int(min(255, (ar + r) * v)), int(min(255, (ag + g) * v)), int(min(255, (ab + b) * v)))
            px[x, y] = (int(r * 0.25), int(g * 0.25), int(b * 0.18))
    rgb = base.convert("RGB")
    out = ImageChops.multiply(rgb, amb.point(lambda c: min(255, c * 1.55)))
    out = ImageChops.add(out, luz)
    # Bloom tenue en los puntos más claros (lámparas, pantalla).
    brillo = out.point(lambda c: 255 if c > 200 else 0).filter(ImageFilter.GaussianBlur(4))
    out = ImageChops.add(out, ImageChops.multiply(brillo, Image.new("RGB", (W, H), (60, 45, 20))))
    # Polvo en suspensión, en la rejilla de píxel.
    r = random.Random(4)
    for _ in range(55):
        x, y = r.randrange(W), r.randrange(H)
        c = out.getpixel((x, y))
        out.putpixel((x, y), tuple(min(255, v + 70) for v in c))
    return out


def main():
    DOC.mkdir(parents=True, exist_ok=True)
    final = iluminar(componer()).resize((W * 4, H * 4), Image.NEAREST)
    final.save(DOC / "muestra_almacen_3_4.png", optimize=True)
    previo = RAIZ / "docs" / "referencias-visuales" / "mvp" / "02_almacen.png"
    if previo.exists():
        comp = Image.new("RGB", (1280, 360))
        comp.paste(Image.open(previo).convert("RGB").resize((640, 360)), (0, 0))
        comp.paste(final.resize((640, 360), Image.NEAREST), (640, 0))
        comp.save(DOC / "comparacion_pr7_vs_cor01.png", optimize=True)
    print("muestra en", DOC)


if __name__ == "__main__":
    main()
