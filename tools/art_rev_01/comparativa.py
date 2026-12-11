"""Comparar capturas P0 a tamaño de juego, sin interpolación."""
from pathlib import Path
from PIL import Image, ImageDraw
docs = Path("docs/art-rev-01")
for escena in ["exterior","contencion","mochila"]:
    antes = Image.open(f"docs/int-02/capturas/{escena}.png").convert("RGB")
    despues = Image.open(docs/f"capturas/{escena}.png").convert("RGB")
    assert antes.size == despues.size == (1280,720)
    hoja = Image.new("RGB",(2560,752),"#202928")
    for x,imagen,titulo in [(0,antes,"INT-02 / 99e52de"),(1280,despues,"ART-REV-01 / revisión del Cartógrafo y del equipo")]:
        hoja.paste(imagen,(x,32))
        ImageDraw.Draw(hoja).text((x+12,8),titulo,fill="#efc27a")
    hoja.save(docs/f"comparativa-{escena}.png")
