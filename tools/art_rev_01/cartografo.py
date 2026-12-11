"""Componer fotogramas nativos desde las planchas originales. Ejecutar desde la raíz."""
import csv
import re
from pathlib import Path
from PIL import Image

docs = Path("docs/art-rev-01")
dest = Path("assets/art_rev_01/cartografo")
dest.mkdir(parents=True, exist_ok=True)
frames = docs / "fotogramas/cartografo"
frames.mkdir(parents=True, exist_ok=True)
base = Path("assets/art_char_01/cartografo")
plantilla = (base/"acciones.tres").read_text(encoding="utf8")
marcha = Image.open(docs/"maestros/marcha.png").convert("RGBA")
gestos = Image.open(docs/"maestros/gestos.png").convert("RGBA")
direcciones = ["sur","norte","este","oeste"]
acciones = ["radio","interaccion","sorpresa","victoria","dano","derrota"]
cortes = [0,188,358,524,689,857,1024]
atlas = Image.new("RGBA",(288,1120))
preview, demoras, ficha = [], [], []
for fila, bloque in enumerate(plantilla.split('[resource]')[1].split('"frames":')[1:]):
    nombre = re.search(r'"name": &"(.*?)"', bloque)[1]
    n = bloque.count('SubResource(')
    fps = float(re.search(r'"speed": ([\d.]+)',bloque)[1])
    if nombre in acciones:
        r = acciones.index(nombre)
        fuente, arriba, abajo = gestos, cortes[r], cortes[r+1]
        indices = [round(i*5/(n-1)) for i in range(n)]
    else:
        r = direcciones.index(nombre.split('_')[1])
        fuente, arriba, abajo = marcha, r*256, (r+1)*256
        indices = [0,5] if n==2 else [0,1,2,4,3,5]
    poses = []
    for c in range(6):
        tile = fuente.crop((c*256,arriba,(c+1)*256,abajo))
        mask = tile.getchannel('A').point(lambda a: 255 if a>=128 else 0)
        tile.putalpha(mask)
        poses.append(tile.crop(mask.getbbox()))
    escala = 78/poses[0].height
    for i,c in enumerate(indices):
        dibujo = poses[c]
        alto = min(79,round(dibujo.height*escala))
        if n==2 and i==1: alto-=1
        dibujo = dibujo.resize((min(47,max(1,round(dibujo.width*escala))),alto),Image.Resampling.BOX)
        dibujo.putalpha(dibujo.getchannel("A").point(lambda a: 255 if a>=128 else 0))
        tile = Image.new("RGBA",(48,80))
        tile.alpha_composite(dibujo, ((48-dibujo.width)//2,80-dibujo.height))
        tile.save(frames/f"{nombre}_{i}.png")
        atlas.alpha_composite(tile,(i*48,fila*80))
        fondo = Image.new("RGB",tile.size,"#253332")
        fondo.paste(tile,mask=tile.getchannel("A"))
        preview.append(fondo.resize((144,240),Image.Resampling.NEAREST))
        demoras.append(round(1000/fps))
        ficha.append([nombre,i,24,80,fps,round(1000/fps,2)])
atlas.save(dest/"acciones.png")
preview[0].save(docs/"cartografo.gif",save_all=True,append_images=preview[1:],duration=demoras,loop=0)
with (docs/"cartografo.csv").open("w",newline="",encoding="utf8") as f:
    writer = csv.writer(f)
    writer.writerow(["animacion","cuadro","pivote_x","pivote_y","fps","duracion_ms"])
    writer.writerows(ficha)
def doble(coincidencia):
    return 'Rect2('+', '.join(str(2*int(k)) for k in coincidencia.groups())+')'
recurso = plantilla.replace("art_char_01","art_rev_01")
recurso = re.sub(r'Rect2\((\d+), (\d+), (\d+), (\d+)\)',doble,recurso)
(dest/"acciones.tres").write_text(recurso,encoding="utf8")
escena=(base/"cartografo.tscn").read_text().replace("art_char_01","art_rev_01").replace("Vector2(-12, -40)","Vector2(-24, -80)\nscale = Vector2(0.5, 0.5)")
(dest/"cartografo.tscn").write_text(escena,encoding="utf8")

