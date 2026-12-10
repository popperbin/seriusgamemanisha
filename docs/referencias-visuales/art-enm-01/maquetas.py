"""Genera las pruebas de lectura a partir de masas dibujadas en la rejilla de juego."""
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
ASSETS = OUT.parents[2] / "assets"
INK = "#29252a"
FONT = ASSETS / "parejas/tipografia/BarlowCondensed-SemiBold.ttf"


def actor(nombre):
    size = {"especimen": (76, 58), "confinado": (56, 66), "guardian": (96, 82)}[nombre]
    im = Image.new("RGBA", size)
    d = ImageDraw.Draw(im)

    def oval(box, color):
        d.ellipse(box, fill=color, outline=INK)

    def poly(points, color):
        d.polygon(points, fill=color, outline=INK)

    if nombre == "especimen":
        oval((20, 29, 73, 54), "#663848")
        oval((55, 43, 75, 57), "#965157")
        oval((13, 6, 69, 46), "#963e50")
        poly([(22, 10), (27, 0), (30, 10)], "#d4b989")
        poly([(43, 8), (51, 1), (51, 11)], "#d4b989")
        oval((19, 22, 44, 46), "#633142")
        oval((21, 29, 29, 36), "#e9ad3e")
        oval((34, 30, 38, 34), "#edb044")
        d.line([(22, 39), (30, 41), (39, 37)], fill="#dfc5a0", width=2)
        oval((1, 30, 22, 57), "#a24b58")
        poly([(0, 49), (4, 38), (11, 34), (19, 37), (22, 45), (15, 49)], "#ceb089")
        oval((50, 10, 59, 17), "#989549")
    elif nombre == "confinado":
        for x, y in [(17, 40), (33, 39)]:
            poly([(x, y), (x+11, y), (x+8, 59), (x+12, 65), (x-4, 65), (x, 56)], "#85816b")
        oval((14, 9, 47, 48), "#656653")
        poly([(14, 17), (8, 28), (4, 49), (8, 53), (12, 47), (17, 31)], "#89856b")
        oval((8, 10, 27, 28), "#9f9a7b")
        poly([(8, 18), (11, 10), (19, 8), (28, 15), (24, 22), (21, 16)], "#c1b397")
        d.rectangle((12, 18, 15, 20), fill="#f6bb4f")
        oval((29, 0, 49, 19), "#ac7042")
        oval((31, 2, 47, 15), "#ddc79a")
        d.line((39, 10, 35, 5), fill=INK, width=2)
        oval((33, 24, 52, 52), "#77735b")
        poly([(29, 13), (34, 14), (40, 32), (52, 30), (50, 39), (35, 45)], "#be8b43")
        oval((40, 47, 54, 60), "#c4844e")
        d.ellipse((45, 51, 56, 57), fill=(0, 0, 0, 0))
    else:
        for x in (2, 76):
            poly([(x, 79), (x+2, 8), (x+15, 8), (x+16, 80)], "#636258")
            d.rectangle((x+4, 13, x+7, 75), fill="#98917a")
            d.rectangle((x, 67, x+15, 70), fill="#c78a42")
        poly([(1, 14), (3, 6), (18, 0), (79, 0), (93, 7), (92, 15), (73, 10), (20, 10)], "#706d61")
        oval((23, 26, 73, 52), "#bcad90")
        oval((24, 25, 57, 56), "#d5c5aa")
        oval((32, 32, 45, 42), "#edb350")
        d.line((38, 34, 38, 40), fill=INK, width=2)
        poly([(36, 48), (47, 47), (45, 64), (44, 72), (51, 78), (35, 81), (33, 74), (39, 62)], "#c7b599")
        oval((35, 74, 49, 81), "#c88b57")
    return im


def render(nombre, titulo):
    boss = actor(nombre)
    boss.save(OUT / f"estudio-{nombre}.png")
    room = Image.open(ASSETS / "art_prod_01/contencion.png").convert("RGBA")
    hero_dir = ASSETS / "art_char_01/cartografo"
    frames = (hero_dir / "acciones.tres").read_text()
    y = int(re.search(r'id="reposo_este_0".*?Rect2\(0, (\d+)', frames, re.S)[1])
    hero = Image.open(hero_dir / "acciones.png").convert("RGBA").crop((0, y, 24, y+40))
    room.alpha_composite(hero, (66, 88))
    room.alpha_composite(boss, (218-boss.width//2, 128-boss.height))
    board = room.resize((1280, 720), Image.Resampling.NEAREST)
    d = ImageDraw.Draw(board)
    def label(x, y, s, px, color="#e6dfc9"):
        d.text((x, y), s, font=ImageFont.truetype(str(FONT), px), fill=color)
    d.rectangle((0, 0, 1279, 68), fill="#171d20")
    d.rectangle((0, 67, 1279, 69), fill="#aa8151")
    label(34, 10, "CONTENCIÓN   /   "+titulo.upper(), 36)
    label(1018, 16, "RONDA 02     •     D6", 28, "#dfbb79")
    d.rectangle((0, 543, 1279, 719), fill="#171d20")
    d.rectangle((0, 543, 1279, 545), fill="#aa8151")
    label(34, 555, "CARTÓGRAFO     PV  3/3", 32)
    label(493, 552, "4 + 1     /     3", 39, "#f0c077")
    label(941, 555, "CRIATURA     PV  2/3", 32)
    label(34, 605, "ENERGÍA   55", 25, "#dfbb79")
    label(494, 606, "Impacto   ·   Criatura −1 PV", 25)
    for x, width, s in [(34, 187, "Tirar dado"), (239, 352, "Impulsar (+1 · −5 energía)"), (1095, 151, "Retirarse")]:
        d.rectangle((x, 653, x+width, 706), fill="#323a3a", outline="#847e68", width=2)
        label(x+15, 660, s, 27)
    board.convert("RGB").save(OUT / f"combate-{nombre}.png")


if __name__ == "__main__":
    for name, title in [("especimen", "El espécimen"), ("confinado", "El confinado"), ("guardian", "El guardián")]:
        render(name, title)

    reading = Image.new("RGB", (320, 180), "#c9c9c9")
    hero = Image.open(ASSETS / "art_char_01/cartografo/acciones.png").convert("RGBA").crop((0, 0, 24, 40))
    actors = [hero, actor("especimen"), actor("confinado"), actor("guardian")]
    for x, sprite in zip((12, 52, 149, 213), actors):
        alpha = sprite.getchannel("A")
        reading.paste(sprite.convert("L"), (x, 87-sprite.height), alpha)
        reading.paste(Image.new("RGB", sprite.size, "#272727"), (x, 177-sprite.height), alpha)
    reading.resize((960, 540), Image.Resampling.NEAREST).save(OUT / "lectura.png")
