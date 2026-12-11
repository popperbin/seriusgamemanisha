"""Inventario de la candidata. Leer desde Git para que las rutas describan INT-02."""
import csv
import io
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from PIL import Image

base = "99e52de"
def git(*args):
    return subprocess.check_output(["git", *args])
archivos = git("ls-tree","-r","--name-only",base).decode().splitlines()
enlaces = defaultdict(set)
visitados = set()
cola = ["project.godot","scripts/flujo.gd","scripts/estado.gd","scenes/core/flujo.tscn"]
while cola:
    padre = cola.pop()
    if padre in visitados or padre not in archivos:
        continue
    visitados.add(padre)
    fuente = git("show",f"{base}:{padre}").decode("utf8")
    rutas = set(re.findall(r'res://([^"\n]+?\.(?:gd|tscn|tres|png|svg|gdshader|ttf))"',fuente))
    if padre == "scripts/flujo.gd":
        rutas.update(f"assets/art_prod_01/{id}.png" for id in ["laboratorio","contencion"])
    for ruta in rutas:
        enlaces[ruta].add(padre)
        if ruta.endswith((".gd",".tscn",".tres",".gdshader")):
            cola.append(ruta)
docs = Path("docs/art-rev-01")
with (docs/"auditoria.csv").open("w",newline="",encoding="utf8") as f:
    t = csv.writer(f)
    t.writerow(["archivo_base","ancho","alto","clasificacion","uso"])
    for ruta in archivos:
        if not ruta.endswith((".png",".jpg",".webp",".svg",".gdshader",".ttf")):
            continue
        tamano = ("","")
        if ruta.endswith((".png",".jpg",".webp")):
            tamano = Image.open(io.BytesIO(git("show",f"{base}:{ruta}"))).size
        if ruta in enlaces:
            estado = "Entrega · conservar"
            if ruta.startswith(("assets/art_char_01","assets/art_enm_02","assets/parejas/")) and ruta.endswith(".png") and "almacen_3_4" not in ruta:
                estado = "Entrega · regenerar"
        elif ruta.startswith(("docs/","entregas/")):
            estado = "Reutilizable · evidencia o referencia"
        else:
            estado = "Reserva · uso jugable no identificado"
        t.writerow([ruta,*tamano,estado," | ".join(sorted(enlaces[ruta]))])

