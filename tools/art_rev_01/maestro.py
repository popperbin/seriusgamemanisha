"""Crear un maestro OpenRaster con una capa editable por fotograma nativo."""
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED
from PIL import Image
import csv

docs = Path("docs/art-rev-01")
atlas = Path("assets/art_rev_01/cartografo/acciones.png")
registros = list(csv.DictReader((docs/"cartografo.csv").open(encoding="utf8")))
clips = list(dict.fromkeys(r["animacion"] for r in registros))
imagen = ET.Element("image",w="288",h="1120",version="0.0.3",name="Cartógrafo A")
pila = ET.SubElement(imagen,"stack")
with ZipFile(docs/"maestros/cartografo.ora","w",ZIP_DEFLATED) as z:
    z.writestr("mimetype","image/openraster",compress_type=ZIP_STORED)
    for fila,clip in enumerate(clips):
        grupo = ET.SubElement(pila,"stack",name=clip)
        for r in [a for a in registros if a["animacion"]==clip]:
            i=int(r["cuadro"])
            nombre=f"{clip}_{i}.png"
            src="data/"+nombre
            ET.SubElement(grupo,"layer",name=nombre[:-4],src=src,x=str(i*48),y=str(fila*80),opacity="1.0",visibility="visible")
            z.write(docs/"fotogramas/cartografo"/nombre,src)
    z.writestr("stack.xml",ET.tostring(imagen,encoding="utf-8",xml_declaration=True))
    z.write(atlas,"mergedimage.png")
    mini=Image.open(atlas)
    mini.thumbnail((256,256))
    out=BytesIO()
    mini.save(out,format="PNG")
    z.writestr("Thumbnails/thumbnail.png",out.getvalue())
