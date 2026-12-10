"""ART-001 — Búnker de abastecimiento (bloqueo con geometría provisional).

Uso (desde la raíz del repo):
  blender -b --factory-startup --python-exit-code 1 -P tools/blender/art001_almacen.py
Opcional, después de "--":  --muestras 32   (prueba rápida)

Genera en docs/referencias-visuales/art-001/:
  art001_almacen_v01.blend         escena fuente (se regenera; no editar a mano sin registrar)
  ref_art001_v01_fondo.png         fondo 1920x1080 (Cycles)
  ref_art001_v01_cuadricula.png    cuadrícula de 1 m + baldosa 0,0 + humano 1,75 m, RGBA transparente
  ref_art001_v01_calibracion.png   cuadrícula sobre el fondo (vista previa)
  art001_puntos.json               píxeles de puerta, terminal, etc. para colocar Area2D
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import iso_estandar as iso  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "docs" / "referencias-visuales" / "art-001"
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
MUESTRAS = int(args[args.index("--muestras") + 1]) if "--muestras" in args else 96

# Sala: x en [-5, 5], y en [-4, 4] (10 x 8 m), muros de 3,6 m.
# Muros traseros: x = -5 (izquierda en pantalla, en sombra) e y = +4 (derecha, iluminado).
L, W, H, E = 5.0, 4.0, 3.6, 0.4

sc = iso.escena_vacia()
iso.mundo("#171D1A", 1.0)
iso.crear_camara()
M = iso.materiales()
ESC = iso.coleccion("ESCENA")
LUZ = iso.coleccion("LUCES")
CAL = iso.coleccion("CALIBRACION")
caja, cil, toro = iso.caja, iso.cilindro, iso.toro
PI = 3.14159265

# --- Arquitectura brutalista ---
caja(ESC, "suelo", (0, 0, -0.15), (2 * L + 2 * E, 2 * W + 2 * E, 0.3), M["hormigon_suelo"], 0)
caja(ESC, "muro_x", (-L - E / 2, 0, H / 2), (E, 2 * W + 2 * E, H), M["hormigon"])
# muro y=+4 con vano de puerta en x [0.5, 2.5], h 2.6
caja(ESC, "muro_y_a", ((-L + 0.5) / 2, W + E / 2, H / 2), (0.5 + L, E, H), M["hormigon"])
caja(ESC, "muro_y_b", ((2.5 + L) / 2, W + E / 2, H / 2), (L - 2.5, E, H), M["hormigon"])
caja(ESC, "dintel", (1.5, W + E / 2, (2.6 + H) / 2), (2.0, E, H - 2.6), M["hormigon"])
caja(ESC, "pasillo_oscuro", (1.5, W + 1.2, 1.3), (2.4, 1.6, 2.6), M["carbon"], 0)
# muretes delanteros cortados (vista en corte)
caja(ESC, "murete_x", (L + E / 2, 0, 0.2), (E, 2 * W + 2 * E, 0.4), M["hormigon"])
caja(ESC, "murete_y", (0, -W - E / 2, 0.2), (2 * L, E, 0.4), M["hormigon"])
# pilastras y cornisa monumental
for y in (-0.4, 3.0):
    caja(ESC, f"pilastra_x_{y}", (-L + 0.15, y, H / 2), (0.3, 0.5, H), M["hormigon"])
for x in (-3.5, 4.0):
    caja(ESC, f"pilastra_y_{x}", (x, W - 0.15, H / 2), (0.5, 0.3, H), M["hormigon"])
caja(ESC, "cornisa_x", (-L - 0.05, 0, H + 0.15), (E + 0.5, 2 * W + 2 * E + 0.2, 0.3), M["hormigon"])
caja(ESC, "cornisa_y", (0.3, W + 0.05, H + 0.15), (9.8, E + 0.5, 0.3), M["hormigon"])

# --- Puerta industrial (entrada) ---
for x in (0.45, 2.55):
    caja(ESC, f"marco_{x}", (x, W - 0.05, 1.3), (0.15, 0.15, 2.6), M["hierro"])
caja(ESC, "marco_sup", (1.5, W - 0.05, 2.65), (2.25, 0.15, 0.15), M["hierro"])
caja(ESC, "puerta_corredera", (2.7, W - 0.18, 1.3), (1.2, 0.1, 2.5), M["acero"])
caja(ESC, "puerta_oxido", (2.7, W - 0.24, 0.25), (1.2, 0.02, 0.4), M["oxido"], 0)
cil(ESC, "lampara_puerta", (1.5, W - 0.2, 3.0), 0.12, 0.3, M["lampara"], rot=(PI / 2, 0, 0))

# --- Terminal SIA ---
caja(ESC, "terminal_base", (-1.5, W - 0.35, 0.55), (1.0, 0.6, 1.1), M["hierro"])
caja(ESC, "terminal_carcasa", (-1.5, W - 0.1, 1.5), (0.95, 0.15, 0.75), M["hierro"])
caja(ESC, "terminal_pantalla", (-1.5, W - 0.19, 1.5), (0.75, 0.04, 0.55), M["terminal"], 0.005)
caja(ESC, "placa_cartel_P08", (-3.2, W - 0.03, 2.3), (1.4, 0.04, 0.6), M["caja_crema"], 0.005)

# --- Estanterías con cajas (muro x) ---
rnd = random.Random(1)
for yc in (-2.0, 1.2):
    for dx in (-0.3, 0.3):
        for dy in (-1.15, 1.15):
            caja(ESC, "poste", (-L + 0.6 + dx, yc + dy, 1.2), (0.08, 0.08, 2.4), M["hierro"], 0)
    for z in (0.35, 1.15, 1.95):
        caja(ESC, "balda", (-L + 0.6, yc, z), (0.7, 2.4, 0.05), M["hierro"], 0.005)
        y = yc - 1.05
        while y < yc + 1.0:
            s = rnd.uniform(0.35, 0.55)
            mat = M[rnd.choice(["pintura_sia", "pintura_sia", "caja_crema", "oxido"])]
            caja(ESC, "caja_estante", (-L + 0.6, y + s / 2, z + 0.025 + s / 2), (0.55, s * 0.9, s), mat)
            y += s + rnd.uniform(0.02, 0.15)
cil(ESC, "lampara_estantes", (-L + 0.25, -0.4, 3.0), 0.12, 0.3, M["lampara"], rot=(0, PI / 2, 0))

# --- Tuberías, válvula y manómetros (cobre / latón) ---
for z in (3.05, 3.3):
    cil(ESC, "tubo_x", (-L + 0.25, -0.2, z), 0.08, 7.6, M["cobre"], rot=(PI / 2, 0, 0))
cil(ESC, "tubo_y", (0, W - 0.25, 3.15), 0.08, 10, M["cobre"], rot=(0, PI / 2, 0))
cil(ESC, "tubo_vertical", (-L + 0.3, W - 0.3, 2.1), 0.07, 2.4, M["cobre"])
toro(ESC, "valvula_volante", (-L + 0.45, W - 0.45, 1.3), 0.22, 0.03, M["laton"], rot=(PI / 2, 0, PI / 4))
cil(ESC, "valvula_cuerpo", (-L + 0.3, W - 0.3, 1.3), 0.11, 0.3, M["laton"])
for y, z in ((2.3, 1.8), (-3.2, 2.5)):
    cil(ESC, "manometro", (-L + 0.03, y, z), 0.15, 0.05, M["marfil"], rot=(0, PI / 2, 0))
    toro(ESC, "manometro_aro", (-L + 0.05, y, z), 0.15, 0.02, M["laton"], rot=(0, PI / 2, 0))

# --- Cajas en el suelo (el centro queda libre para superponer la interfaz) ---
caja(ESC, "palet", (3.0, -2.0, 0.06), (1.4, 1.2, 0.12), M["hierro"], 0.01)
for pos, dims, m in [((2.7, -2.3, 0.42), (0.6, 0.6, 0.6), "pintura_sia"), ((3.35, -2.3, 0.42), (0.6, 0.6, 0.6), "caja_crema"),
                     ((2.7, -1.65, 0.42), (0.6, 0.6, 0.6), "pintura_sia"), ((3.0, -2.0, 1.02), (0.6, 0.6, 0.6), "oxido"),
                     ((3.9, -0.4, 0.3), (0.6, 0.6, 0.6), "pintura_sia"), ((-2.8, -3.2, 0.25), (0.5, 0.5, 0.5), "caja_crema")]:
    caja(ESC, "caja_suelo", pos, dims, M[m])

# --- Decadencia: humedad, óxido, vegetación ---
o = cil(ESC, "charco", (0.6, -0.9, 0.004), 0.9, 0.004, M["charco"], lados=32)
o.scale = (1.0, 0.6, 1.0)
for y in (-1.6, 0.6, 2.0):
    caja(ESC, "chorreon_oxido", (-L + 0.005, y, 2.2), (0.01, 0.18, 1.3), M["oxido"], 0)
for i in range(7):
    p = (-L + 0.3 + rnd.uniform(0, 0.6), W - 0.3 - rnd.uniform(0, 0.8), 0.08)
    iso.bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rnd.uniform(0.18, 0.32), location=p)
    v = iso._al(iso.bpy.context.active_object, ESC)
    v.name, v.scale = "vegetacion", (1, 1, 0.45)
    v.data.materials.append(M["vegetacion"])
for x in (-2.0, -1.3, 3.2):
    v = cil(ESC, "vegetacion_cornisa", (x, W + 0.2, H + 0.32), 0.25, 0.08, M["vegetacion"], lados=10)

# --- Luz: sol base fijo + ámbar dominante (almacén) + verde de terminal ---
iso.luz_base(LUZ)
iso.luz_puntual(LUZ, "ambar_central", (0.5, 0.0, 3.3), 500, "#D7A34D", 0.5)
iso.luz_puntual(LUZ, "ambar_puerta", (1.5, W - 0.5, 2.9), 120, "#D7A34D")
iso.luz_puntual(LUZ, "ambar_estantes", (-L + 0.6, -0.4, 2.9), 150, "#D7A34D")
iso.luz_puntual(LUZ, "verde_terminal", (-1.5, W - 0.7, 1.5), 25, "#A1BF82")

# --- Calibración ---
iso.cuadricula(CAL, -5, 5, -4, 4)
info = iso.verificar_proyeccion()

# --- Render ---
SALIDA.mkdir(parents=True, exist_ok=True)
fondo = str(SALIDA / "ref_art001_v01_fondo.png")
grid = str(SALIDA / "ref_art001_v01_cuadricula.png")

CAL.hide_render = True
iso.config_render_fondo(sc, MUESTRAS)
sc.render.filepath = fondo
iso.bpy.ops.render.render(write_still=True)

ESC.hide_render, LUZ.hide_render, CAL.hide_render = True, True, False
iso.config_render_cuadricula(sc)
sc.render.filepath = grid
iso.bpy.ops.render.render(write_still=True)

iso.alpha_over(fondo, grid, str(SALIDA / "ref_art001_v01_calibracion.png"))
iso.exportar_puntos(str(SALIDA / "art001_puntos.json"), {
    "origen_suelo": (0, 0, 0),
    "puerta": (1.5, W, 1.3),
    "terminal_pantalla": (-1.5, W - 0.2, 1.5),
    "estanteria_a": (-L + 0.6, -2.0, 1.2),
    "estanteria_b": (-L + 0.6, 1.2, 1.2),
    "valvula": (-L + 0.45, W - 0.45, 1.3),
    "cajas_palet": (3.0, -2.0, 0.7),
    "placa_cartel_P08": (-3.2, W - 0.05, 2.3),
    "zona_libre_centro": (0.5, -1.0, 0.0),
}, info)

# Deja el .blend listo para renderizar el fondo al abrirlo.
ESC.hide_render, LUZ.hide_render, CAL.hide_render = False, False, True
iso.config_render_fondo(sc, MUESTRAS)
sc.render.filepath = fondo
iso.bpy.ops.wm.save_as_mainfile(filepath=str(SALIDA / "art001_almacen_v01.blend"), compress=True)
print("[art001] listo:", SALIDA)
