"""Pasa un render a pixel art: rejilla de 640×360, paleta reducida sin tramado y ampliación ×2 sin suavizado.
Uso: python tools/arte/pixelar.py entrada.png salida.png [colores]"""
import sys
from PIL import Image

def pixelar(entrada, salida, colores=64, base=(640, 360), escala=2):
    im = Image.open(entrada).convert("RGB").resize(base, Image.BOX)
    im = im.quantize(colors=colores, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).convert("RGB")
    im.resize((base[0] * escala, base[1] * escala), Image.NEAREST).save(salida, optimize=True)

if __name__ == "__main__":
    pixelar(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 64)
