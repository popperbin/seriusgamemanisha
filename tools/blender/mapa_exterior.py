"""Mapa exterior del MVP: páramo con los tres búnkeres (almacén, laboratorio, contención) y la antena.
Reutiliza la cámara de iso_estandar.py y las piezas de biblioteca_industrial.py (PR #4, misma carpeta).

Uso: blender -b --python tools/blender/mapa_exterior.py -- SALIDA.png [muestras]
Después: python tools/arte/pixelar.py SALIDA.png assets/fondos/mapa_exterior.png
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
import iso_estandar as iso  # noqa: E402
import biblioteca_industrial as bib  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:]
SALIDA, MUESTRAS = args[0], int(args[1]) if len(args) > 1 else 48
PI = math.pi

sc = iso.escena_vacia()
iso.mundo("#3A3529", 1.0)
cam = iso.crear_camara((-1.5, 2.0, 0))
cam.data.ortho_scale *= 1.6   # mapa: más área que la sala; no se usa la rejilla de baldosas
M = bib.materiales_v2()
M["arena"] = bib.material("arena", "#BBA982", "#7D6D4C", escala=0.5, rough=0.95, bump=0.4, semilla=3)
M["camino"] = bib.material("camino", "#6B6250", "#4A4438", escala=1.2, rough=0.9, bump=0.2, semilla=5)
ESC, TXT, LUZ = iso.coleccion("ESCENA"), iso.coleccion("TEXTOS"), iso.coleccion("LUCES")
rnd = random.Random(7)
S = bib.Pieza(ESC, "mapa", TXT)

S.caja("suelo", (0, 0, -0.1), (70, 70, 0.2), M["arena"], 0)
# Caminos que unen los tres accesos con la antena del centro.
ANTENA = (-1.0, 0.0)
BUNKERES = [  # (centro, rótulo, color de luz)
    ((-9.0, -3.5), "ALMACÉN 03", "#E8B865"),
    ((-8.0, 9.0), "LABORATORIO 07", "#9FE3D2"),
    ((5.5, 6.5), "CONTENCIÓN 12", "#FF5A3C"),
]
for (bx, by), _, _ in BUNKERES:
    dx, dy = ANTENA[0] - bx, ANTENA[1] - (by - 2.2)
    largo = math.hypot(dx, dy)
    S.caja("camino", ((bx + ANTENA[0]) / 2, (by - 2.2 + ANTENA[1]) / 2, 0.005), (largo, 1.1, 0.01), M["camino"], 0,
           rot=(0, 0, math.atan2(dy, dx)))

for (bx, by), rotulo, luz in BUNKERES:
    # Búnker semienterrado: cuerpo, losa volada y contrafuertes. La puerta mira a -y (hacia la cámara).
    S.caja("bunker_cuerpo", (bx, by + 1.0, 1.3), (5.0, 4.0, 2.6), M["hormigon"], 0.03)
    S.caja("bunker_losa", (bx, by + 0.9, 2.8), (5.8, 4.6, 0.45), M["hormigon_liso"], 0.03)
    for s in (-1, 1):
        S.caja("bunker_contrafuerte", (bx + s * 2.7, by + 0.6, 0.9), (0.6, 1.6, 1.8), M["hormigon"], 0.03)
    S.caja("bunker_franja", (bx, by - 1.0 + 0.004, 0.45), (5.0, 0.01, 0.5), M["pintura_muro"], 0)
    bib.puerta_blindada(ESC, M, 1.6, 2.1, 0.5, rotulo, nombre=f"puerta_{rotulo}", col_texto=TXT).colocar((bx, by - 1.0, 0), "y")
    bib.lampara_jaula(ESC, M, f"lampara_{rotulo}").colocar((bx + 1.6, by - 1.45, 2.0), "y")
    iso.luz_puntual(LUZ, f"luz_{rotulo}", (bx + 1.6, by - 1.8, 1.9), 120, luz, 0.1)
    iso.luz_puntual(LUZ, f"vano_{rotulo}", (bx - 0.3, by - 0.6, 1.2), 25, luz, 0.3)
    bib.escombros(S, M, (bx - 2.6, by - 1.6, 0), rnd, 7, 0.6)
    bib.mata(S, M, (bx + 2.8, by - 1.2, 0), rnd, 5, 0.4)
    bib.enredadera(S, M, (bx - 1.8, by - 1.05, 2.6), 1.4, rnd)

# Antena de la Última Señal: mástil con tirantes y luz roja de baliza.
ax, ay = ANTENA
S.cil("antena_mastil", (ax, ay, 3.0), 0.09, 6.0, M["hierro"], lados=10)
for k in range(5):
    S.cil("antena_aro", (ax, ay, 1.2 + k * 1.1), 0.22, 0.05, M["oxido"], lados=12)
for a in (0.3, 2.4, 4.5):
    tx, ty = ax + math.cos(a) * 2.2, ay + math.sin(a) * 2.2
    S.cil("antena_tirante", ((ax + tx) / 2, (ay + ty) / 2, 2.6), 0.015, math.hypot(2.2, 5.2), M["acero"],
          rot=(math.atan2(2.2, 5.2) * -1, 0, a - PI / 2 + PI), lados=6)
S.esfera("antena_baliza", (ax, ay, 6.1), 0.12, M["lampara"])
iso.luz_puntual(LUZ, "baliza", (ax, ay, 6.2), 60, "#FF5A3C", 0.1)
S.caja("antena_caseta", (ax - 1.0, ay + 0.9, 0.6), (1.2, 1.0, 1.2), M["pintura_sia"], 0.02)

# Propaganda SIA en el cruce y restos por el páramo.
bib.cartel_p08(ESC, M, col_texto=TXT).colocar((2.2, -3.1, 0.9), "y")
for x in (1.6, 2.8):
    S.cil("cartel_poste", (x, -3.05, 0.9), 0.05, 1.8, M["hierro"], lados=8)
for _ in range(30):
    x, y = rnd.uniform(-18, 14), rnd.uniform(-12, 18)
    if min(math.hypot(x - bx, y - by) for (bx, by), _, _ in BUNKERES) > 3.5:
        (bib.mata if rnd.random() < 0.5 else bib.escombros)(S, M, (x, y, 0), rnd)
for k in range(10):   # bloques de hormigón caídos
    x, y = rnd.uniform(-16, 12), rnd.uniform(-10, 16)
    S.caja("bloque", (x, y, 0.25), (rnd.uniform(0.6, 1.4), rnd.uniform(0.5, 1.0), 0.5), M["hormigon_liso"], 0.05,
           rot=(0, rnd.uniform(-0.15, 0.15), rnd.uniform(0, PI)))

iso.luz_base(LUZ, 3.2, "#FFE1B8")
iso.config_render_fondo(sc, MUESTRAS)
sc.render.filepath = SALIDA
bpy.ops.render.render(write_still=True)
print("[mapa_exterior] listo:", SALIDA)
