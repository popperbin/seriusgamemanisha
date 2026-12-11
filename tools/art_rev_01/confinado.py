"""Exportar los dibujos de producción y el maestro ORA a la rejilla del encuentro."""
import csv
import math
import re
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
import numpy as np
from PIL import Image, ImageDraw

docs = Path("docs/art-rev-01")
src = docs/"maestros"
dest = Path("assets/art_rev_01/confinado")
frames = docs/"fotogramas/confinado"
for p in (dest,frames): p.mkdir(exist_ok=True,parents=True)
size = (192,132)
pivot = (96,132)
# Índices de dibujo conservados por la dirección de cada movimiento.
seleccion = {
    "reposo": (1,0,[0,1,2,3]), "impulso": (1,1,[0,2,3]), "preparacion": (1,2,[0,2,3]),
    "ataque": (2,0,[0,1,2,3]), "dano": (2,1,[0,1,2]), "defensa": (2,2,[0,1,2]),
    "derrota": (3,0,[0,1,2,3]), "victoria": (3,1,[0,1,2]), "retirada": (3,2,[0,1,2,3])
}
base = Path("assets/art_enm_02")
template = (base/"confinado.tres").read_text(encoding="utf8")
atlas = Image.new("RGBA",(size[0]*4,size[1]*9))
ora = ET.Element("image",version="0.0.3",name="El Confinado",w=str(atlas.width),h=str(atlas.height))
stack=ET.SubElement(ora,"stack")
preview,demoras,catalogo = [],[],[]
def calibrar_aguja(sprite, clip, cuadro):
    # El disco de marfil ocupa el punto alto del hombro. Conservar su bisel dibujado.
    pix = np.asarray(sprite)
    alto,ancho = pix.shape[:2]
    y,x = np.indices((alto,ancho))
    cara = (pix[:,:,0]>192) & (pix[:,:,1]>154) & (pix[:,:,2]>100) & (pix[:,:,3]==255)
    cara &= (x>ancho*.45) & (y<alto*.33)
    yy,xx=np.where(cara)
    if len(xx)<10:
        raise ValueError((clip,cuadro,"esfera ilegible"))
    cx,cy=round(np.median(xx)),round(np.median(yy))
    radio=max(3,round((np.percentile(xx,92)-np.percentile(xx,8))*.32))
    grados={"reposo":-120,"preparacion":-108,"ataque":-76,"derrota":-150}.get(clip,-106)+cuadro*4
    angulo=math.radians(grados)
    lapiz=ImageDraw.Draw(sprite)
    lapiz.line((cx,cy,cx+round(math.cos(angulo)*radio),cy+round(math.sin(angulo)*radio)),fill="#493224")
    lapiz.point((cx,cy),fill="#76462b")

with ZipFile(src/"confinado.ora","w",ZIP_DEFLATED) as z:
    z.writestr("mimetype","image/openraster",compress_type=ZIP_STORED)
    for clip,(plancha,fila,indices) in seleccion.items():
        imagen=Image.open(src/f"confinado-{plancha}.png").convert("RGBA")
        capa=ET.SubElement(stack,"stack",name=clip)
        fps=float(re.search(r'"name":&"'+clip+r'","speed":([\d.]+)',template)[1])
        for i,col in enumerate(indices):
            # La mano de contacto cruza el límite de la celda matemática en la plancha.
            cortes=[0,327 if (plancha,fila)==(2,0) else 362,724,1086,1448]
            dibujo=imagen.crop((cortes[col],fila*362,cortes[col+1],(fila+1)*362))
            mascara=dibujo.getchannel("A").point(lambda a:255 if a>=128 else 0)
            dibujo.putalpha(mascara)
            dibujo=dibujo.crop(mascara.getbbox())
            dibujo=dibujo.resize(tuple(round(d*.42) for d in dibujo.size),Image.Resampling.BOX)
            alfa=dibujo.getchannel("A").point(lambda a:255 if a>=128 else 0)
            dibujo.putalpha(alfa)
            calibrar_aguja(dibujo,clip,i)
            # Centro de los apoyos visibles; el aro llega a la misma línea durante la caída.
            y,x=np.where(np.asarray(alfa)>0)
            apoyo=round(x[y>=y.max()-4].mean())
            px,py=pivot[0]-apoyo,130-dibujo.height
            assert px>=0 and py>=0 and px+dibujo.width<=size[0], (clip,i,px,py)
            celda=Image.new("RGBA",size)
            celda.alpha_composite(dibujo,(px,py))
            nombre=f"{clip}_{i}"
            ficha=frames/(nombre+".png")
            celda.save(ficha)
            region=re.search(r'id="'+nombre+r'"\]\s+atlas = [^\n]+\s+region = Rect2\(\d+,(\d+),56,66\)',template)
            nivel=int(region[1])//66
            ox,oy=i*size[0],nivel*size[1]
            atlas.alpha_composite(celda,(ox,oy))
            z.write(ficha,"data/"+nombre+".png")
            ET.SubElement(capa,"layer",name=nombre,src="data/"+nombre+".png",x=str(ox),y=str(oy),visibility="visible",opacity="1.0")
            catalogo.append([clip,i,*size,*pivot,round(1000/fps),{"ataque_1":"contacto","derrota_3":"aro_suelo"}.get(nombre,"")])
            fondo=Image.new("RGB",size,"#253332")
            fondo.paste(celda,mask=celda.getchannel("A"))
            preview.append(fondo.resize((384,264),Image.Resampling.NEAREST))
            demoras.append(round(1000/fps))
    atlas.save(dest/"confinado.png")
    z.write(dest/"confinado.png","mergedimage.png")
    z.writestr("stack.xml",ET.tostring(ora,encoding="utf8",xml_declaration=True))
    mini=atlas.copy()
    mini.thumbnail((256,256))
    buffer=BytesIO()
    mini.save(buffer,format="PNG")
    z.writestr("Thumbnails/thumbnail.png",buffer.getvalue())
recurso=template.replace("assets/art_enm_02","assets/art_rev_01/confinado")
recurso=re.sub(r'Rect2\((\d+),(\d+),56,66\)',lambda m:f"Rect2({int(m[1])//56*192},{int(m[2])*2},192,132)",recurso)
(dest/"confinado.tres").write_text(recurso,encoding="utf8")
with (docs/"confinado.csv").open("w",newline="",encoding="utf8") as f:
    t=csv.writer(f)
    t.writerow(["clip","cuadro","ancho","alto","pivote_x","pivote_y","ms","marca"])
    t.writerows(catalogo)
preview[0].save(docs/"confinado.gif",save_all=True,append_images=preview[1:],duration=demoras,loop=0,disposal=2)
# Comparar el tamaño dibujado en el juego: ×4 en INT-02 y ×2 en ART-REV-01.
anterior=Image.open(base/"confinado.png").crop((0,0,56,66)).resize((224,264),Image.Resampling.NEAREST)
modelo=Image.open(src/"confinado-referencia.png").crop((491,615,728,846))
nuevo=Image.open(frames/"reposo_0.png").resize((384,264),Image.Resampling.NEAREST)
panel=Image.new("RGB",(1080,340),"#27312f")
tinta=ImageDraw.Draw(panel)
for centro,titulo,im in [(175,"INT-02   /   56 x 66",anterior),(520,"MODELO   /   0d93324",modelo),(888,"ART-REV-01   /   REPOSO",nuevo)]:
    panel.paste(im,(centro-im.width//2,304-im.height),im.getchannel("A") if im.mode=="RGBA" else None)
    tinta.text((centro-94,16),titulo,fill="#f2cea0")
panel.save(docs/"comparativa-confinado.png")

