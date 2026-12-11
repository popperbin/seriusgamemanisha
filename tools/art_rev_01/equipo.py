"""Exportar el equipo a partir de la lámina original de Astra. Ejecutar desde la raíz."""
from pathlib import Path
from PIL import Image, ImageDraw

destino = Path("assets/art_rev_01/equipo")
maestro = Image.open("docs/art-rev-01/maestros/equipo.png").convert("RGBA")
objetos = "mochila mochila_abierta radio botiquin agua barras racion inyeccion caja".split()
iconos = {}
for i, nombre in enumerate(objetos):
    x, y = i % 3, i // 3
    limites_y = [0, 418, 800, maestro.height]
    recorte = maestro.crop((maestro.width*x//3, limites_y[y], maestro.width*(x+1)//3, limites_y[y+1]))
    recorte = recorte.crop(recorte.getchannel("A").point(lambda a: 255 if a >= 128 else 0).getbbox())
    recorte.thumbnail((54,54), Image.Resampling.BOX)
    recorte.putalpha(recorte.getchannel("A").point(lambda a: 255 if a>=128 else 0))
    pieza = Image.new("RGBA",(64,64))
    pieza.alpha_composite(recorte, ((64-recorte.width)//2,(64-recorte.height)//2))
    iconos[nombre] = pieza
for nombre, objeto in [("inventario_normal","mochila"),("inventario_enfocado","mochila"),("inventario_activo","mochila_abierta"),("radio_pendiente","radio")]:
    pieza = iconos[objeto].copy()
    tinta = ImageDraw.Draw(pieza)
    if nombre == "inventario_enfocado":
        for x, dx in [(1,1),(62,-1)]:
            for y,dy in [(1,1),(62,-1)]:
                tinta.line([(x+7*dx,y),(x,y),(x,y+7*dy)],fill="#f4c785",width=2)
    if nombre == "radio_pendiente":
        tinta.rectangle((41,2,62,17),fill="#263233",outline="#efba67",width=2)
        tinta.line([(43,5),(51,11),(60,5)],fill="#fff0ac",width=2)
    iconos[nombre] = pieza
atlas = Image.new("RGBA",(64*4,64*4))
for i,(nombre,pieza) in enumerate(iconos.items()):
    pieza.save(destino/(nombre+".png"))
    atlas.alpha_composite(pieza,((i%4)*64,(i//4)*64))
atlas.save("docs/art-rev-01/equipo.png")
