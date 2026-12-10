"""ART-001 v02 — Búnker de abastecimiento: referencia artística (pendiente de aprobación de Mateo).

Misma cámara, escala, origen, resolución y sol que v01 (iso_estandar.py). Misma sala de 10 x 8 m,
misma puerta y misma zona libre; cambian arquitectura, materiales, maquinaria e identidad SIA.
Las piezas salen de biblioteca_industrial.py para reutilizarlas en ART-002/003/004.

Uso (desde la raíz del repo):
  blender -b --factory-startup --python-exit-code 1 -P tools/blender/art001_almacen_v02.py
Opcional, después de "--":  --muestras 16   (prueba rápida)

Genera en docs/referencias-visuales/art-001/:
  art001_almacen_v02.blend              escena fuente (colección TEXTOS separada: se puede ocultar y re-renderizar)
  ref_art001_v02_fondo.png              fondo 1920x1080
  ref_art001_v02_cuadricula.png         cuadrícula de 1 m + baldosa 0,0 + humano 1,75 m (RGBA)
  ref_art001_v02_calibracion.png        cuadrícula sobre el fondo
  ref_art001_comparacion_v01_v02.png    v01 (izquierda) y v02 (derecha) a media resolución
  art001_v02_puntos.json                píxeles de los puntos de interés para Area2D
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import biblioteca_industrial as bib  # noqa: E402
import iso_estandar as iso  # noqa: E402

bpy, PI = iso.bpy, bib.PI
RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "docs" / "referencias-visuales" / "art-001"
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
MUESTRAS = int(args[args.index("--muestras") + 1]) if "--muestras" in args else 128

# Sala igual que v01: x en [-5, 5], y en [-4, 4]. Muros más gruesos y altos (monumentalidad).
L, W, H, E = 5.0, 4.0, 4.0, 0.6
PUERTA = (0.5, 2.5, 2.6)          # x0, x1, alto del vano (igual que v01)
TUBO = 0.78                       # separación de los tubos al muro (libra pilastras, dintel y ménsulas)

sc = iso.escena_vacia()
iso.mundo("#171D1A", 1.0)
iso.crear_camara()
M = bib.materiales_v2()
ESC, TXT = iso.coleccion("ESCENA"), iso.coleccion("TEXTOS")
LUZ, CAL = iso.coleccion("LUCES"), iso.coleccion("CALIBRACION")
rnd = random.Random(2)
S = bib.Pieza(ESC, "sala", TXT)     # piezas sueltas en coordenadas de mundo
cx = lambda: (PI / 2, 0, PI / 2)    # rotación de texto pegado al muro x (mira a +x)

# --- Arquitectura brutalista ---------------------------------------------------
S.caja("suelo", (0, 0, -0.15), (2 * L + 2 * E, 2 * W + 2 * E, 0.3), M["hormigon_suelo"], 0)
S.caja("muro_x", (-L - E / 2, 0, H / 2), (E, 2 * W + 2 * E, H), M["hormigon"], 0.02)
S.caja("muro_y_a", ((-L + PUERTA[0]) / 2, W + E / 2, H / 2), (PUERTA[0] + L, E, H), M["hormigon"], 0.02)
S.caja("muro_y_b", ((PUERTA[1] + L) / 2, W + E / 2, H / 2), (L - PUERTA[1], E, H), M["hormigon"], 0.02)
S.caja("muro_y_dintel", (1.5, W + E / 2, (PUERTA[2] + H) / 2), (2.0, E, H - PUERTA[2]), M["hormigon"], 0.02)
S.caja("murete_x", (L + E / 2, 0, 0.25), (E, 2 * W + 2 * E, 0.5), M["hormigon_liso"], 0.02)
S.caja("murete_y", (0, -W - E / 2, 0.25), (2 * L, E, 0.5), M["hormigon_liso"], 0.02)
S.caja("cornisa_x", (-L - 0.1, 0, H + 0.175), (1.0, 2 * W + 2 * E, 0.35), M["hormigon_liso"], 0.03)
S.caja("cornisa_y", (0.2, W + 0.1, H + 0.175), (9.6, 1.0, 0.35), M["hormigon_liso"], 0.03)
S.caja("zocalo_x", (-L + 0.06, 0, 0.1), (0.12, 2 * W, 0.2), M["hormigon_liso"], 0.01)
for x0, x1 in ((-L, PUERTA[0] - 0.45), (PUERTA[1] + 0.45, L)):
    S.caja("zocalo_y", ((x0 + x1) / 2, W - 0.06, 0.1), (x1 - x0, 0.12, 0.2), M["hormigon_liso"], 0.01)
    # pintura corporativa SIA en el primer metro (zócalo pintado) con filete crema
    S.caja("pintura_y", ((x0 + x1) / 2, W - 0.005, 0.73), (x1 - x0, 0.01, 1.06), M["pintura_muro"], 0)
    S.caja("filete_y", ((x0 + x1) / 2, W - 0.007, 1.29), (x1 - x0, 0.012, 0.05), M["pintura_crema"], 0)
S.caja("pintura_x", (-L + 0.005, 0, 0.73), (0.01, 2 * W, 1.06), M["pintura_muro"], 0)
S.caja("filete_x", (-L + 0.007, 0, 1.29), (0.012, 2 * W, 0.05), M["pintura_crema"], 0)
for y, cod in ((-3.6, "A-01"), (-0.45, "A-02"), (2.6, "A-03")):
    bib.pilar_muro(ESC, M, alto=H, codigo=cod, nombre=f"pilar_{cod}", col_texto=TXT).colocar((-L, y, 0), "x")
for x, cod in ((-3.2, "A-04"), (4.0, "A-05")):
    bib.pilar_muro(ESC, M, alto=H, codigo=cod, nombre=f"pilar_{cod}", col_texto=TXT).colocar((x, W, 0), "y")

# Pasillo de acceso tras la puerta: corto y bajo para quedar oculto tras el muro (solo se ve por el vano)
S.caja("pasillo_suelo", (1.5, W + E + 0.9, -0.15), (2.6, 1.8, 0.3), M["hormigon_suelo"], 0)
for x in (0.35, 2.65):
    S.caja("pasillo_muro", (x, W + E + 0.9, 1.35), (0.3, 1.8, 2.7), M["hormigon_liso"], 0)
S.caja("pasillo_fondo", (1.5, W + E + 1.9, 1.35), (2.6, 0.2, 2.7), M["hormigon_liso"], 0)
S.caja("pasillo_techo", (1.5, W + E + 0.9, 2.65), (2.6, 1.8, 0.1), M["carbon"], 0)

# --- Acceso: portal profundo y puerta blindada entreabierta ----------------------
puerta = bib.puerta_blindada(ESC, M, 2.0, PUERTA[2], 0.45, "ALMACÉN 03", col_texto=TXT).colocar((1.5, W, 0), "y")
lamp_puerta = bib.lampara_jaula(ESC, M, "lampara_puerta").colocar((PUERTA[1] + 0.225, W - 0.45, 2.25), "y")
for k in range(10):   # umbral con franjas de peligro
    S.caja("umbral", (PUERTA[0] + 0.1 + k * 0.2, W - 0.2, 0.002), (0.1, 0.4, 0.004),
           M["ambar_pintura" if k % 2 == 0 else "carbon"], 0)
for x in (0.75, 2.25):  # pasillo pintado desde la puerta
    S.caja("linea_suelo", (x, 2.2, 0.002), (0.08, 2.4, 0.004), M["pintura_sia"], 0)
S.texto("rotulo_suelo", "03", (1.5, 1.6, 0.006), 0.6, M["ambar_pintura"], rot=(0, 0, PI / 2), tipo="inter")
for x in (-2.5, 2.5):   # juntas de dilatación
    S.caja("junta", (x, 0, 0.002), (0.025, 2 * W, 0.004), M["carbon"], 0)
S.caja("junta", (0, -2.0, 0.002), (2 * L, 0.025, 0.004), M["carbon"], 0)

# --- Identidad SIA: terminal, tubo de envío, emblema, cartel P08 ---------------------
terminal = bib.terminal_sia(ESC, M, col_texto=TXT).colocar((-1.0, W, 0), "y")
tubo = bib.tubo_neumatico(ESC, M, 0.9, H, col_texto=TXT).colocar((-0.3, W, 0), "y")
bib.emblema_sia(ESC, M["pintura_marfil"], 0.55, "emblema_SIA_muro").colocar((-1.0, W - 0.01, 2.45), "y")
bib.placa(ESC, M, "ASISTENCIA · ABASTECIMIENTO", 0.9, 0.12, "pintura_sia", "pintura_marfil", 0.05,
          "placa_servicio", TXT).colocar((-1.0, W - 0.01, 2.15), "y")
bib.cartel_p08(ESC, M, col_texto=TXT).colocar((-2.3, W - 0.01, 1.85), "y")
S.texto("rotulo_sector_a", "SECTOR A · RACIONES", (-L + 0.004, -2.05, 2.72), 0.13, M["pintura_marfil"], rot=cx())
S.texto("rotulo_sector_b", "SECTOR B · AGUA", (-L + 0.004, 1.05, 2.72), 0.13, M["pintura_marfil"], rot=cx())
reles = bib.panel_reles(ESC, M, col_texto=TXT).colocar((4.68, W, 0), "y")

# --- Estanterías con cajas normalizadas (muro x) ----------------------------------
for yc, cod, tipos in ((-2.05, "A-11", ("racion", "racion", "racion", "sia", "oxido")),
                       (1.05, "B-12", ("agua", "agua", "agua", "racion", "oxido"))):
    bib.estanteria(ESC, M, rnd, 2.2, (0.3, 1.1, 1.9), 0.6, 2.5, 0.25, tipos, cod, f"estanteria_{cod}",
                   TXT).colocar((-L, yc, 0), "x")

# --- Steampunk funcional: depósito, colector con válvula, tuberías ---------------------
deposito = bib.deposito_presion(ESC, M, rnd, col_texto=TXT).colocar((-L + TUBO, -3.6, 0), rot_z=PI / 4)
for x in (-4.6, -4.0):   # colector en la esquina: dos bajantes que entran en la cornisa
    bib.tuberia(S, M["cobre"], [(x, W - 0.2, 0.2), (x, W - 0.2, H)], 0.07, 1.2, "bajante", M["laton"])
bib.tuberia(S, M["cobre"], [(-4.6, W - 0.2, 0.75), (-4.0, W - 0.2, 0.75)], 0.06, 2, "puente", M["laton"])
valvula = bib.valvula_volante(ESC, M).colocar((-4.0, W - 0.08, 1.4), "y")
for (x, z, r) in ((-4.6, 1.75, 0.13), (-4.6, 1.2, 0.1)):
    bib.manometro(ESC, M, r, rnd.uniform(-0.3, 1.0), "manometro_colector").colocar((x, W - 0.28, z), "y")
bib.manometro(ESC, M, 0.16, 0.9, "manometro_muro").colocar((-L + 0.01, 2.0, 1.75), "x")
# Dos líneas por los muros traseros, libres de pilastras, dintel y ménsulas. La de hierro entra en el muro
# antes del cartel para no tapar cartel, emblema ni rótulo de la puerta.
bib.tuberia(S, M["cobre"], [(-L + TUBO, -W, 3.45), (-L + TUBO, W - TUBO, 3.45), (L, W - TUBO, 3.45)], 0.08, 1.6,
            "linea_cobre", M["laton"])
bib.tuberia(S, M["hierro"], [(-L + TUBO, -W, 3.0), (-L + TUBO, W - TUBO, 3.0), (-2.75, W - TUBO, 3.0),
                             (-2.75, W, 3.0)], 0.07, 1.6, "linea_hierro", M["laton"])
bib.tuberia(S, M["hierro"], [(-L + TUBO, -3.6, 2.3), (-L + TUBO, -3.6, 3.0)], 0.06, 2, "subida_deposito")
for x in (-3.8, 0.2, 3.3):   # abrazaderas que sujetan las líneas al muro y
    S.caja("abrazadera", (x, W - TUBO / 2, 3.22), (0.06, TUBO, 0.06), M["hierro"], 0.005)
for y in (-2.9, 0.4, 2.0):   # y al muro x
    S.caja("abrazadera", (-L + TUBO / 2, y, 3.22), (TUBO, 0.06, 0.06), M["hierro"], 0.005)

# --- Luces de pared (ámbar dominante del almacén) -------------------------------------
lamparas = [lamp_puerta]
for y in (-0.45, 2.6):
    lamparas.append(bib.lampara_jaula(ESC, M, "lampara_pilar").colocar((-L + 0.45, y, 2.45), "x"))
for x in (-3.2, 4.0):
    lamparas.append(bib.lampara_jaula(ESC, M, "lampara_pilar").colocar((x, W - 0.45, 2.45), "y"))

# --- Cajas en el suelo (centro libre para la interfaz) ------------------------------------
pal = bib.Pieza(ESC, "palet", TXT)
pal.caja("palet", (0, 0, 0.06), (1.4, 1.2, 0.12), M["hierro"], 0.01)
for pos, t in (((-0.33, -0.28, 0.42), "racion"), ((0.33, -0.28, 0.42), "agua"), ((-0.33, 0.32, 0.42), "racion"),
               ((0.33, 0.32, 0.42), "sia"), ((0.0, 0.0, 1.02), "oxido")):
    bib.caja_etiquetada(pal, M, pos, (0.6, 0.58, 0.6), t, rnd, ("-y", "+x"), "caja_palet")
pal.colocar((3.0, -2.0, 0), rot_z=0)
for pos, rz, t in (((3.9, -0.4, 0), 0.25, "agua"), ((-3.0, -3.3, 0), -0.4, "racion"), ((-3.6, 0.3, 0), 0.9, "oxido")):
    c = bib.Pieza(ESC, "caja_suelta", TXT)
    bib.caja_etiquetada(c, M, (0, 0, 0.27), (0.55, 0.5, 0.54), t, rnd, ("-y", "+x"), "caja_suelta")
    c.colocar(pos, rot_z=rz)

# --- Decadencia: humedad, óxido, vegetación, escombros -----------------------------------
o = S.cil("charco", (0.6, -0.9, 0.004), 0.9, 0.004, M["charco"], lados=32)
o.scale = (1.0, 0.6, 1.0)
bib.rejilla(S, M, (0.0, -0.2, 0))
for x in (-1.9, 0.2, 3.3):
    S.caja("chorreon_oxido", (x, W - 0.004, 2.25), (0.16, 0.008, 1.3), M["oxido"], 0)
for y in (-2.9, 0.4, 2.0):
    S.caja("chorreon_oxido", (-L + 0.004, y, 2.25), (0.008, 0.16, 1.3), M["oxido"], 0)
bib.mata(S, M, (-4.3, 3.1, 0), rnd, 5, 0.3, "musgo")
bib.helecho(S, M, (-3.85, 3.3, 0), rnd)
bib.mata(S, M, (2.2, -3.6, 0), rnd, 4, 0.25, "musgo")
bib.helecho(S, M, (1.9, -3.5, 0), rnd, 7)
for x in (-3.8, -1.6, 2.9):
    bib.mata(S, M, (x, W + 0.15, H + 0.33), rnd, 4, 0.3, "musgo")
for y in (-1.5, 1.8):
    bib.mata(S, M, (-L - 0.15, y, H + 0.33), rnd, 4, 0.3, "musgo")
bib.enredadera(S, M, (3.3, W - 0.42, H - 0.02), 1.7, rnd)
bib.enredadera(S, M, (3.45, W - 0.42, H - 0.02), 1.1, rnd)
bib.enredadera(S, M, (-L + 0.42, -2.95, H - 0.02), 1.3, rnd, normal=(1, 0, 0))
bib.escombros(S, M, (3.3, 3.2, 0), rnd, 7, 0.35)
bib.escombros(S, M, (-0.8, -3.5, 0), rnd, 4, 0.3)
bib.papeles(S, M, (-3.2, 0.9, 0), rnd, 6, 0.5)
bib.papeles(S, M, (2.0, -1.3, 0), rnd, 3, 0.3)

# --- Luz: sol base fijo + ámbar dominante + verde de terminal ----------------------------
iso.luz_base(LUZ)
iso.luz_puntual(LUZ, "ambar_relleno", (0.5, 0.0, 3.8), 260, "#D7A34D", 1.0)
for i, lp in enumerate(lamparas):
    iso.luz_puntual(LUZ, f"ambar_lampara_{i}", lp.a_mundo(bib.LAMPARA_BULBO), 110 if i else 90, "#E8B865", 0.08)
iso.luz_puntual(LUZ, "verde_terminal", terminal.a_mundo((0, -0.9, 1.5)), 35, "#A1BF82", 0.3)
iso.luz_puntual(LUZ, "ambar_pasillo", (1.5, W + E + 1.2, 2.3), 40, "#D7A34D", 0.2)

# --- Calibración y puntos ----------------------------------------------------------------
iso.cuadricula(CAL, -5, 5, -4, 4)
info = iso.verificar_proyeccion()
puntos = {
    "origen_suelo": (0, 0, 0),
    "puerta": (1.5, W, 1.3),
    "terminal_pantalla": terminal.a_mundo(bib.TERMINAL_PANTALLA),
    "tubo_envio": tubo.a_mundo((0, -0.38, 0.9)),
    "estanteria_a": (-L + 0.45, -2.05, 1.2),
    "estanteria_b": (-L + 0.45, 1.05, 1.2),
    "valvula": valvula.a_mundo((0, -0.33, 0)),
    "deposito": (-L + TUBO, -3.6, 1.2),
    "panel_reles": reles.a_mundo((0, -0.27, 1.45)),
    "cajas_palet": (3.0, -2.0, 0.7),
    "cartel_P08": (-2.3, W - 0.05, 1.85),
    "zona_libre_centro": (0.5, -1.0, 0.0),
}

# --- Render -------------------------------------------------------------------------------
SALIDA.mkdir(parents=True, exist_ok=True)
fondo = str(SALIDA / "ref_art001_v02_fondo.png")
grid = str(SALIDA / "ref_art001_v02_cuadricula.png")
CAL.hide_render = True
iso.config_render_fondo(sc, MUESTRAS)
sc.render.filepath = fondo
bpy.ops.render.render(write_still=True)

ESC.hide_render, TXT.hide_render, LUZ.hide_render, CAL.hide_render = True, True, True, False
iso.config_render_cuadricula(sc)
sc.render.filepath = grid
bpy.ops.render.render(write_still=True)

iso.alpha_over(fondo, grid, str(SALIDA / "ref_art001_v02_calibracion.png"))
iso.exportar_puntos(str(SALIDA / "art001_v02_puntos.json"), puntos, info)


def comparar(ruta_a, ruta_b, ruta_salida):
    """v01 | v02 lado a lado, cada uno a media resolución (1920 x 540)."""
    import numpy as np
    imgs = [bpy.data.images.load(r) for r in (ruta_a, ruta_b)]
    mitades = [np.array(i.pixels[:]).reshape(iso.RES_Y // 2, 2, iso.RES_X // 2, 2, 4).mean(axis=(1, 3)) for i in imgs]
    out = np.concatenate(mitades, axis=1)
    out[:, iso.RES_X // 2 - 2:iso.RES_X // 2 + 2, :3] = 0.9   # separador
    res = bpy.data.images.new("comparacion", iso.RES_X, iso.RES_Y // 2, alpha=True)
    res.pixels[:] = out.ravel()
    res.filepath_raw, res.file_format = ruta_salida, "PNG"
    res.save()
    for i in imgs + [res]:
        bpy.data.images.remove(i)


v01 = SALIDA / "ref_art001_v01_fondo.png"
if v01.exists():
    comparar(str(v01), fondo, str(SALIDA / "ref_art001_comparacion_v01_v02.png"))

# Deja el .blend listo para renderizar el fondo al abrirlo.
ESC.hide_render, TXT.hide_render, LUZ.hide_render, CAL.hide_render = False, False, False, True
iso.config_render_fondo(sc, MUESTRAS)
sc.render.filepath = fondo
bpy.ops.wm.save_as_mainfile(filepath=str(SALIDA / "art001_almacen_v02.blend"), compress=True)
print("[art001 v02] listo:", SALIDA)
