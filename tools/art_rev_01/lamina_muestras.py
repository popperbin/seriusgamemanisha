"""Disponer recortes del framebuffer a 1:1 para comparar huella y silueta."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

d=Path("docs/art-rev-01/muestras")
font=ImageFont.truetype("assets/parejas/tipografia/IBMPlexMono-Medium.ttf",16)
hoja=Image.new("RGB",(1280,424),"#202927")
tinta=ImageDraw.Draw(hoja)
tinta.text((20,14),"CONTENCIÓN   /   Recortes a tamaño de juego · 1 píxel de captura = 1 píxel de lámina",font=font,fill="#ddc79a")
for indice,nombre in enumerate(["48x56","56x56","56x66"]):
    foto=Image.open(d/f"contencion_{nombre}.png")
    x=258+indice*337
    hoja.paste(foto.crop((715,220,1040,520)),(x,87))
    tinta.text((x,58),nombre.replace("x","×")+" px",font=font,fill="#f0d5ad")
    if indice==0:
        hoja.paste(foto.crop((210,220,445,520)),(12,87))
        tinta.text((12,58),"Cartógrafo · 24×40",font=font,fill="#f0d5ad")
hoja.save(d/"comparativa.png")
