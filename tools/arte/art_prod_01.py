"""Compile the P0 environment art from a local, audited ART-RES-01 library."""

import argparse
import json
from hashlib import sha256
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageOps

from cor03 import compuerta

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "assets/art_prod_01"
COR03 = ROOT / "assets/cor03"
SIZE = (320, 180)


def load(path):
    return Image.open(path).convert("RGBA")


def verify_library(root):
    items = json.loads((root / "inventario.json").read_text(encoding="utf-8-sig"))
    paths = {}
    for pack in items["reusable_packs"]:
        for item in pack["files"]:
            path = root / "recursos_abiertos" / pack["key"] / item["name"]
            if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                raise ValueError(f"Unexpected library file: {path}")
            paths[pack["id"], item["name"]] = path
    for item in items["project_art"]["inspected_remote_files"]:
        path = ROOT / "docs/referencias-visuales/art-cor-03" / item["title"]
        if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"Unexpected ART-COR-03 file: {path}")
    print(f"Verified {len(paths)} library files and 9 ART-COR-03 images")
    return paths


def tile(sheet, x, y):
    return sheet.crop((x * 16, y * 16, (x + 1) * 16, (y + 1) * 16))


def tone(img, dark, light, amount):
    ramp = ImageOps.colorize(ImageOps.grayscale(img), dark, light).convert("RGBA")
    ramp.putalpha(img.getchannel("A"))
    return Image.blend(img, ramp, amount)


def remove_swatch(img, key):
    result = img.copy()
    channel = result.getchannel("A")
    channel.putdata([0 if pixel[:3] == key else pixel[3] for pixel in img.getdata()])
    result.putalpha(channel)
    return result


def place(img, part, x, y):
    img.alpha_composite(part, (x, y))


def prop(img, name, x, y):
    place(img, load(COR03 / f"{name}_0.png"), x, y)


def interior(shape, floor, wall, route):
    img = Image.new("RGBA", SIZE, "#0d1318")
    mask = Image.new("L", SIZE)
    ImageDraw.Draw(mask).polygon(shape, fill=255)
    surface = Image.new("RGBA", SIZE, floor)
    d = ImageDraw.Draw(surface)
    d.line(route, fill=wall, width=34, joint="curve")
    d.line(route, fill=floor, width=30, joint="curve")
    d.line(route, fill=ImageOps.colorize(Image.new("L", (1, 1), 64), floor, wall).getpixel((0, 0)), width=26, joint="curve")
    for y in range(56, 180, 16):
        for x in range(-8 + (y // 16 % 2) * 8, 320, 16):
            d.line((x, y, x + 13, y), fill="#232b2c")
            d.point((x, y + 1), fill="#68736a")
    img.paste(surface, mask=mask)
    d = ImageDraw.Draw(img)
    d.line(shape + [shape[0]], fill=wall, width=3, joint="curve")
    return img


def gallery(img, start, end, y, atlas):
    for x in range(start, end, 16):
        place(img, tile(atlas, 2, 0), x, y)
        place(img, tile(atlas, 4 if (x - start) % 64 == 0 else 2, 4), x, y + 16)
        place(img, tile(atlas, 4 if (x - start) % 64 == 0 else 2, 5), x, y + 32)


def industrial_tiles(factory, pipes):
    sheet = Image.new("RGBA", (80, 16))
    regions = [
        tone(tile(factory, 0, 6), "#101b22", "#6e8b7f", .83),
        tone(tile(factory, 9, 9), "#141b20", "#d7a55b", .62),
        tone(tile(pipes, 3, 2), "#231919", "#a38a6b", .9),
        tone(tile(pipes, 1, 0), "#231919", "#a38a6b", .9),
        tone(tile(factory, 0, 6), "#1e1c24", "#877067", .85),
    ]
    for i, region in enumerate(regions):
        place(sheet, region, i * 16, 0)
    return sheet


def laboratory(atlas, modules):
    img = interior([(16, 60), (46, 31), (274, 31), (304, 59), (304, 133),
                    (277, 160), (205, 160), (205, 179), (151, 179), (151, 158),
                    (44, 158), (16, 133)], "#364741", "#71887e",
                   [(178, 179), (178, 124), (229, 124), (229, 105)])
    gallery(img, 48, 272, 31, atlas)
    for x in range(48, 144, 16):
        place(img, tile(modules, 0, 0), x, 120)
        place(img, tile(modules, 1, 0), x, 136)
    for x in range(96, 208, 16):
        place(img, tile(modules, 2, 0), x, 55)
    place(img, tile(modules, 3, 0), 144, 68)
    prop(img, "recicladora", 105, 62)
    prop(img, "terminal", 212, 57)
    prop(img, "estante", 27, 70)
    prop(img, "bidon_verde", 266, 106)
    prop(img, "caja_b", 64, 102)
    return img


def containment(atlas, factory, modules):
    img = interior([(38, 49), (67, 23), (252, 23), (282, 51), (282, 119),
                    (251, 151), (198, 151), (181, 177), (140, 177), (122, 151),
                    (68, 151), (38, 120)], "#423b3a", "#94746a",
                   [(160, 178), (160, 100), (160, 78)])
    gallery(img, 64, 256, 24, atlas)
    for y in range(92, 140, 16):
        place(img, tile(modules, 4, 0), 72, y)
        place(img, tile(modules, 4, 0), 232, y)
    for x in (99, 114, 191, 206):
        place(img, tone(tile(factory, 10, 9), "#281b25", "#bf9564", .45), x, 92)
    prop(img, "lector", 195, 64)
    prop(img, "camara", 103, 43)
    prop(img, "bidon_rojo", 229, 85)
    prop(img, "caja_a", 66, 73)
    prop(img, "lampara", 101, 68)
    prop(img, "lampara", 214, 68)
    return img


def facility(kind):
    sizes = {"almacen": (60, 44), "laboratorio": (55, 50), "contencion": (61, 48)}
    w, h = sizes[kind]
    img = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(img)
    if kind == "almacen":
        d.polygon([(1, 27), (8, 13), (20, 8), (48, 8), (57, 19), (59, 42), (2, 42)], fill="#161d23")
        d.polygon([(3, 27), (8, 15), (19, 10), (47, 10), (55, 20), (57, 31), (4, 31)], fill="#6f7564")
        d.polygon([(9, 16), (47, 16), (52, 25), (5, 25)], fill="#515c55")
        d.rectangle((14, 28, 46, 40), fill="#383c37")
        d.rectangle((21, 27, 42, 39), fill="#171b21", outline="#ab8961")
        for x in range(24, 42, 4):
            d.line((x, 30, x, 38), fill="#535950")
    elif kind == "laboratorio":
        d.rectangle((2, 28, 52, 48), fill="#242f36")
        d.polygon([(3, 29), (11, 21), (46, 21), (53, 28)], fill="#89918a")
        d.rectangle((11, 29, 44, 38), fill="#3f6163", outline="#9da998")
        for x in range(14, 45, 6):
            d.line((x, 31, x, 34), fill="#9cc6b6")
        d.line((28, 4, 28, 21), fill="#9aab9e", width=2)
        d.ellipse((19, 2, 39, 11), fill="#8e978b", outline="#3e5156")
        d.line((31, 2, 25, 10), fill="#545e5b")
        d.rectangle((22, 39, 32, 47), fill="#1c282e", outline="#739b95")
    else:
        d.rectangle((3, 25, 57, 45), fill="#455156", outline="#21282d")
        for x in (4, 42):
            d.rectangle((x, 12, x + 14, 44), fill="#59635e", outline="#242e34")
            d.polygon([(x, 12), (x + 3, 7), (x + 11, 7), (x + 14, 12)], fill="#7e8272")
            d.line((x + 2, 15, x + 2, 37), fill="#777e70")
            d.rectangle((x + 5, 17, x + 9, 19), fill="#bd7060")
        d.rectangle((22, 27, 38, 45), fill="#19212a", outline="#948078")
        d.line((23, 32, 37, 32), fill="#a96f62", width=2)
    return img


def exterior(sheet, bridge):
    img = Image.new("RGBA", SIZE, "#262f3c")
    d = ImageDraw.Draw(img)
    d.polygon([(0, 40), (38, 16), (81, 36), (128, 9), (179, 35), (221, 12),
               (255, 27), (280, 12), (320, 33), (320, 180), (0, 180)], fill="#35424a")
    d.polygon([(0, 71), (56, 42), (97, 63), (129, 45), (229, 52), (277, 37),
               (320, 46), (320, 180), (0, 180)], fill="#435252")
    west = [(0, 83), (34, 66), (79, 61), (110, 67), (124, 91), (124, 117),
            (99, 141), (52, 154), (0, 165)]
    east = [(187, 84), (216, 68), (261, 66), (287, 72), (319, 64), (319, 167),
            (279, 159), (246, 147), (205, 139), (187, 116)]
    cliff = sheet.crop((300, 33, 324, 90))
    for terrace in (west, east):
        mask = Image.new("L", SIZE)
        ImageDraw.Draw(mask).polygon(terrace, fill=255)
        face = Image.new("RGBA", SIZE)
        front_edge = terrace[5:]
        if terrace is east:
            front_edge = list(reversed(front_edge))
        for (x1, y1), (x2, y2) in zip(front_edge, front_edge[1:]):
            for x in range(min(x1, x2), max(x1, x2) + 1, 15):
                y = round(y1 + (y2 - y1) * (x - x1) / (x2 - x1))
                place(face, cliff, x, y - 6)
        place(img, face, 0, 0)
        top = Image.new("RGBA", SIZE, "#61694f" if terrace is west else "#666d54")
        grit = ImageDraw.Draw(top)
        rng = Random(312)
        for _ in range(320):
            x, y = rng.randrange(320), rng.randrange(61, 174)
            grit.line((x, y, x + rng.randrange(1, 5), y),
                      fill=rng.choice(["#5b624d", "#6d7558", "#73795c"]))
        img.paste(top, mask=mask)
        ImageDraw.Draw(img).line(front_edge, fill="#888266", width=2, joint="curve")
    d = ImageDraw.Draw(img)
    d.line([(43, 127), (52, 105), (75, 103), (99, 112), (124, 110)], fill="#c4ad7b", width=9)
    d.line([(187, 110), (217, 106), (244, 116), (248, 129), (264, 138), (285, 138), (285, 125)],
           fill="#c4ad7b", width=9)
    d.line([(244, 116), (234, 94), (232, 89)], fill="#c4ad7b", width=7)
    for x, y in [(12, 95), (54, 137), (93, 82), (107, 116), (199, 102), (208, 120),
                 (255, 91), (267, 144), (301, 87), (9, 143), (314, 119), (86, 129)]:
        place(img, tile(sheet, 3, 6), x, y)
    boulder = sheet.crop((16, 16, 48, 48))
    for pos in [(2, 106), (72, 117), (89, 65), (192, 110), (290, 75)]:
        place(img, boulder.resize((22, 22), Image.Resampling.NEAREST), *pos)
    place(img, bridge, 117, 93)
    for kind, x, y in [("almacen", 25, 62), ("laboratorio", 206, 43), ("contencion", 255, 80)]:
        part = facility(kind)
        part.save(OUTPUT / f"instalacion_{kind}.png")
        place(img, part, x, y)
    return img


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    paths = verify_library(parser.parse_args().library)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    atlas = load(COR03 / "tiles_almacen.png")
    factory = load(paths["AB-01", "Tilemap/tilemap_packed.png"])
    pipes = load(paths["AB-06", "pipe_tileset_v3.png"])
    modules = industrial_tiles(factory, pipes)
    mountain = remove_swatch(load(paths["AB-02", "png/tileset.png"]), (99, 92, 86))
    mountain = tone(mountain, "#232c3f", "#bab486", .56)
    bridge = tone(load(paths["AB-02", "png/bridge.png"]), "#201b25", "#c3a674", .65)
    bridge = bridge.resize((78, 39), Image.Resampling.NEAREST)
    for name, img in {
        "laboratorio": laboratory(atlas, modules),
        "contencion": containment(atlas, factory, modules),
        "exterior": exterior(mountain, bridge),
        "modulos_industriales": modules,
        "atlas_montana": mountain,
        "puente": bridge,
    }.items():
        img.save(OUTPUT / f"{name}.png")
    gate = Image.new("RGBA", (256, 62))
    for i, (opening, light) in enumerate([(0, "#b7493d"), (0, "#ffc569"), (8, "#ffc569"), (26, "#86ee8a")]):
        frame = Image.fromarray(compuerta(opening))
        for x in (3, 58, 9, 52):
            y = 12 if x in (3, 58) else 58
            ImageDraw.Draw(frame).rectangle((x, y, x + 2, y + 1), fill=light)
        place(gate, frame, i * 64, 0)
    gate.save(OUTPUT / "compuerta_03.png")
    steam = load(paths["AB-05", "steam_wall_sheet.png"])
    sheet = Image.new("RGBA", (500, 25))
    for i in range(20):
        x = (i * 5 // 2) * 64
        frame = steam.crop((x, 0, x + 64, 64)).resize((25, 25), Image.Resampling.NEAREST)
        place(sheet, frame, 25 * i, 0)
    sheet.save(OUTPUT / "vapor.png")
    load(paths["AB-04", "Default/circle_b.png"]).save(OUTPUT / "mascara_luz.png")


if __name__ == "__main__":
    main()
