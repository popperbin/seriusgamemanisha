"""Compone las pantallas de título, victoria y derrota a partir de los fondos ya pixelados (sin texto:
el texto lo pone Godot). Uso: python tools/arte/pantallas.py"""
from pathlib import Path
from PIL import Image, ImageEnhance

F = Path(__file__).resolve().parents[2] / "assets" / "fondos"
S = Path(__file__).resolve().parents[2] / "assets" / "sprites" / "combate"


def tinte(im, color, k):
    return Image.blend(im, Image.new("RGB", im.size, color), k)


def vineta(im, fuerza=0.75):
    w, h = im.size
    m = Image.radial_gradient("L").resize((w, h)).point(lambda v: int(v * fuerza))
    return Image.composite(Image.new("RGB", im.size, (8, 9, 8)), im, m)


mapa = Image.open(F / "mapa_exterior.png").convert("RGB")
vineta(ImageEnhance.Brightness(tinte(mapa, (23, 29, 26), 0.35)).enhance(0.7)).save(F / "pantalla_titulo.png", optimize=True)
vineta(tinte(ImageEnhance.Brightness(mapa).enhance(1.05), (239, 194, 122), 0.18), 0.55).save(F / "pantalla_victoria.png", optimize=True)

# Derrota: contención en penumbra roja con el mutante en primer plano (×3).
sala = vineta(ImageEnhance.Brightness(tinte(Image.open(F / "sala_contencion.png").convert("RGB"), (60, 8, 6), 0.4)).enhance(0.6), 0.85)
mut = Image.open(S / "mutante.png").convert("RGBA")
mut = mut.resize((mut.width * 3, mut.height * 3), Image.NEAREST)
sala = sala.convert("RGBA")
sala.alpha_composite(mut, ((sala.width - mut.width) // 2 - 120, sala.height - mut.height - 30))
sala.convert("RGB").save(F / "pantalla_derrota.png", optimize=True)
print("pantallas listas en", F)
