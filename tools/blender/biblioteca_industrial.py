"""Biblioteca industrial de MATNICHAN (v01): materiales con desgaste y componentes modulares.

Se apoya en iso_estandar.py (cámara, escala, luz base); no cambia el estándar.
Cada componente se construye en coordenadas locales con el mismo convenio:
  - frente hacia -y, espalda contra el muro en y = 0, suelo en z = 0, metros;
  - .colocar(pos, muro="y") lo deja contra el muro del fondo-derecha (mira a -y);
  - .colocar(pos, muro="x") lo deja contra el muro del fondo-izquierda (mira a +x).
Así una misma pieza sirve para almacén, laboratorio, contención o mapa.

Ejecutado directamente genera la ficha de la biblioteca y un .blend con cada
componente marcado como asset (Asset Browser de Blender):
  blender -b --factory-startup --python-exit-code 1 -P tools/blender/biblioteca_industrial.py
"""
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import iso_estandar as iso  # noqa: E402

PI = math.pi
ROT_MURO = {"y": 0.0, "x": PI / 2}


# --- Materiales con desgaste procedural (sin texturas externas) -------------
def _c(v):
    return iso.hex_lin(v) if isinstance(v, str) else v


def _v(nt, sock, val):
    if isinstance(val, bpy.types.NodeSocket):
        nt.links.new(val, sock)
    else:
        sock.default_value = _c(val)


def _s(socks, nombre, tipo=None):
    return next(s for s in socks if s.name == nombre and (tipo is None or s.type == tipo))


def _mix(nt, fac, a, b, modo="MIX"):
    n = nt.nodes.new("ShaderNodeMix")
    n.data_type, n.blend_type, n.clamp_result = "RGBA", modo, True
    _v(nt, _s(n.inputs, "Factor", "VALUE"), fac)
    _v(nt, _s(n.inputs, "A", "RGBA"), a)
    _v(nt, _s(n.inputs, "B", "RGBA"), b)
    return _s(n.outputs, "Result", "RGBA")


def _mixf(nt, fac, a, b):
    n = nt.nodes.new("ShaderNodeMix")
    n.data_type = "FLOAT"
    _v(nt, _s(n.inputs, "Factor", "VALUE"), fac)
    _v(nt, _s(n.inputs, "A", "VALUE"), a)
    _v(nt, _s(n.inputs, "B", "VALUE"), b)
    return _s(n.outputs, "Result", "VALUE")


def _op(nt, op, a, b=0.0):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    _v(nt, n.inputs[0], a)
    _v(nt, n.inputs[1], b)
    return n.outputs[0]


def _rango(nt, val, a, b, c=0.0, d=1.0):
    n = nt.nodes.new("ShaderNodeMapRange")
    n.clamp = True
    _v(nt, n.inputs[0], val)
    for i, x in enumerate((a, b, c, d), start=1):
        n.inputs[i].default_value = x
    return n.outputs[0]


def _ruido(nt, vec, escala, detalle=6.0, rug=0.55):
    n = nt.nodes.new("ShaderNodeTexNoise")
    _v(nt, n.inputs["Vector"], vec)
    n.inputs["Scale"].default_value = escala
    n.inputs["Detail"].default_value = detalle
    n.inputs["Roughness"].default_value = rug
    return n.outputs["Fac"]


def _mapeo(nt, vec, escala=(1, 1, 1), desplazar=(0, 0, 0)):
    n = nt.nodes.new("ShaderNodeMapping")
    _v(nt, n.inputs["Vector"], vec)
    n.inputs["Location"].default_value = desplazar
    n.inputs["Scale"].default_value = escala
    return n.outputs["Vector"]


def _eje(nt, vec, i):
    n = nt.nodes.new("ShaderNodeSeparateXYZ")
    _v(nt, n.inputs[0], vec)
    return n.outputs[i]


def material(nombre, a, b, *, escala=1.0, rough=0.8, metal=0.0, bump=0.15, encofrado=0.0,
             chorreones=0.0, humedad=0.0, polvo=0.0, desconchado=0.0, bajo="#6B4430",
             patina=0.0, color_patina="#5E8C78", emision=None, fuerza_em=0.0, semilla=0.0):
    """Principled con capas: base manchada, encofrado de tablas, chorreones, humedad baja,
    pintura desconchada, pátina y polvo sobre caras horizontales. Coordenadas de objeto en metros."""
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    m.diffuse_color = _c(a)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    co = _mapeo(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], desplazar=(semilla, semilla * 1.7, 0))
    base = _ruido(nt, co, escala, 8)
    col = _mix(nt, _rango(nt, base, 0.3, 0.75), a, b)
    rv, mv, alt = rough, metal, base

    if encofrado:   # marcas horizontales de tablas de 0,3 m (hormigón visto)
        w = nt.nodes.new("ShaderNodeTexWave")
        w.wave_type, w.bands_direction = "BANDS", "Z"
        _v(nt, w.inputs["Vector"], co)
        w.inputs["Scale"].default_value = 1.05
        w.inputs["Distortion"].default_value = 1.2
        linea = _rango(nt, w.outputs["Fac"], 0.88, 1.0)
        col = _mix(nt, _op(nt, "MULTIPLY", linea, encofrado), col, (0.55, 0.55, 0.5, 1), "MULTIPLY")
        alt = _op(nt, "SUBTRACT", alt, _op(nt, "MULTIPLY", linea, 0.4))
    if chorreones:  # manchas verticales de agua y óxido
        r = _ruido(nt, _mapeo(nt, co, (6, 6, 0.3)), 1.0, 3)
        mask = _op(nt, "MULTIPLY", _rango(nt, r, 0.55, 0.72), chorreones)
        col = _mix(nt, mask, col, (0.52, 0.47, 0.4, 1), "MULTIPLY")
    if humedad:     # oscurece y abrillanta el primer metro
        z = _eje(nt, geo.outputs["Position"], 2)
        g = _rango(nt, z, 0.0, 1.1, 1.0, 0.0)
        h = _op(nt, "MULTIPLY", _op(nt, "MULTIPLY", g, _rango(nt, _ruido(nt, co, escala * 0.7, 4), 0.35, 0.65)), humedad)
        col = _mix(nt, h, col, (0.55, 0.57, 0.53, 1), "MULTIPLY")
        rv = _mixf(nt, h, rv, 0.35)
    if desconchado:  # pintura saltada que deja ver metal/óxido
        umbral = 0.68 - 0.14 * desconchado
        mask = _rango(nt, _ruido(nt, co, 4.5, 12, 0.7), umbral, umbral + 0.03)
        col = _mix(nt, mask, col, bajo)
        rv = _mixf(nt, mask, rv, 0.85)
    if patina:      # cardenillo en cobre, ennegrecido en latón
        mask = _op(nt, "MULTIPLY", _rango(nt, _ruido(nt, co, 2.5, 6), 0.45, 0.7), patina)
        col = _mix(nt, mask, col, color_patina)
        rv, mv = _mixf(nt, mask, rv, 0.85), _mixf(nt, mask, mv, 0.1)
    if polvo:       # polvo color arena solo en caras que miran arriba
        arriba = _rango(nt, _eje(nt, geo.outputs["Normal"], 2), 0.5, 0.95)
        d = _op(nt, "MULTIPLY", _op(nt, "MULTIPLY", arriba, _rango(nt, _ruido(nt, co, 1.2, 5), 0.3, 0.7, 0.4, 1.0)), polvo)
        col = _mix(nt, d, col, "#BBA982")
        rv = _mixf(nt, d, rv, 0.95)

    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    _v(nt, vor.inputs["Vector"], co)
    vor.inputs["Scale"].default_value = escala * 14
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = bump
    bmp.inputs["Distance"].default_value = 0.02
    _v(nt, bmp.inputs["Height"], _op(nt, "ADD", _op(nt, "MULTIPLY", alt, 0.6), _op(nt, "MULTIPLY", vor.outputs["Distance"], 0.4)))
    nt.links.new(bmp.outputs["Normal"], p.inputs["Normal"])
    _v(nt, p.inputs["Base Color"], col)
    _v(nt, p.inputs["Roughness"], rv)
    _v(nt, p.inputs["Metallic"], mv)
    if emision:
        p.inputs["Emission Color"].default_value = _c(emision)
        p.inputs["Emission Strength"].default_value = fuerza_em
    return m


def materiales_v2():
    """Biblioteca v2. HEX de docs/direccion-artistica.md §3; el desgaste es procedural."""
    mat = material
    return {
        "hormigon": mat("MAT2_hormigon", "#7B7C71", "#8E8F83", escala=0.9, rough=0.92, bump=0.25,
                        encofrado=0.45, chorreones=0.7, humedad=0.6, polvo=0.6),
        "hormigon_liso": mat("MAT2_hormigon_liso", "#808176", "#8E8F83", escala=1.1, rough=0.9, bump=0.2,
                             chorreones=0.4, humedad=0.5, polvo=0.7, semilla=3.1),
        "hormigon_suelo": mat("MAT2_hormigon_suelo", "#4F5149", "#686A60", escala=0.55, rough=0.85, bump=0.2,
                              humedad=0.45, polvo=0.55),
        "hierro": mat("MAT2_hierro", "#41464A", "#33383B", escala=2.0, rough=0.55, metal=0.7,
                      desconchado=0.35, polvo=0.4),
        "acero": mat("MAT2_acero", "#697A73", "#5A6963", escala=2.0, rough=0.5, metal=0.6,
                     desconchado=0.25, polvo=0.4),
        "pintura_sia": mat("MAT2_pintura_sia", "#526B42", "#46593A", escala=2.2, rough=0.6,
                           desconchado=0.55, bajo="#41464A", polvo=0.5),
        "pintura_muro": mat("MAT2_pintura_muro", "#526B42", "#46593A", escala=1.5, rough=0.7,
                            desconchado=0.6, bajo="#7B7C71", humedad=0.5),
        "pintura_crema": mat("MAT2_pintura_crema", "#D6CBB0", "#C2B697", escala=2.0, rough=0.75,
                             desconchado=0.35, bajo="#956449", polvo=0.4),
        "laton": mat("MAT2_laton", "#A68B50", "#8E7442", escala=3.0, rough=0.35, metal=1.0, bump=0.05,
                     patina=0.45, color_patina="#5F5634"),
        "cobre": mat("MAT2_cobre", "#A66A45", "#8E5A3B", escala=2.5, rough=0.4, metal=1.0, bump=0.05,
                     patina=0.5, color_patina="#5E8C78"),
        "oxido": mat("MAT2_oxido", "#956449", "#6B4430", escala=3.0, rough=0.9, metal=0.25, bump=0.35),
        "carbon": iso._principled("MAT2_carbon", "#252A25", 0.95),
        "marfil": iso._principled("MAT2_marfil", "#DDD4B8", 0.45),
        "pintura_marfil": mat("MAT2_pintura_marfil", "#DDD4B8", "#C9BFA2", escala=6, rough=0.8,
                              desconchado=0.45, bajo="#7B7C71"),
        "ambar_pintura": mat("MAT2_ambar_pintura", "#D7A34D", "#B98A40", escala=3, rough=0.7,
                             desconchado=0.5, bajo="#5E6058", polvo=0.5),
        "agua_etiqueta": iso._principled("MAT2_agua_etiqueta", "#6797A4", 0.6),
        "rojo": iso._principled("MAT2_rojo", "#B7493D", 0.5),
        "terminal": iso._principled("MAT2_terminal", "#29362C", 0.3, 0.0, "#A1BF82", 1.3),
        "lampara": iso._principled("MAT2_lampara", "#D7A34D", 0.3, 0.0, "#E8B865", 14.0),
        "indicador": iso._principled("MAT2_indicador", "#D7A34D", 0.3, 0.0, "#D7A34D", 6.0),
        "vegetacion": mat("MAT2_vegetacion", "#646E48", "#3F4A2E", escala=4, rough=0.85, bump=0.3),
        "musgo": mat("MAT2_musgo", "#59663D", "#3A4529", escala=6, rough=0.95, bump=0.4, semilla=2.0),
        "charco": iso._principled("MAT2_charco", "#3A4039", 0.06),
        "papel": mat("MAT2_papel", "#D6CBB0", "#BBA982", escala=3, rough=0.9, bump=0.1),
    }


# --- Texto con las fuentes que trae Blender (Inter / DejaVu Sans Mono, licencias libres) ----
_FUENTES = {}


def fuente(tipo="mono"):
    if tipo not in _FUENTES:
        f = None
        if tipo == "mono":
            ruta = Path(bpy.utils.system_resource("DATAFILES")) / "fonts" / "DejaVuSansMono.woff2"
            try:
                f = bpy.data.fonts.load(str(ruta), check_existing=True)
            except (RuntimeError, TypeError):
                f = None   # sin la fuente, Blender usa la integrada
        _FUENTES[tipo] = f
    return _FUENTES[tipo]


def texto(col, nombre, cuerpo, centro, tam, mat, rot=(PI / 2, 0, 0), tipo="mono", extr=0.002, alin="CENTER"):
    """Texto plano. rot por defecto: pegado a una cara que mira a -y, leyendo hacia +x."""
    cu = bpy.data.curves.new(nombre, "FONT")
    cu.body, cu.size, cu.extrude, cu.space_line = cuerpo, tam, extr, 0.95
    cu.align_x, cu.align_y = alin, "CENTER"
    f = fuente(tipo)
    if f:
        cu.font = f
    o = bpy.data.objects.new(nombre, cu)
    o.location, o.rotation_euler = centro, rot
    o.data.materials.append(mat)
    col.objects.link(o)
    return o


# --- Pieza: grupo de primitivas en coordenadas locales ----------------------
class Pieza:
    """Primitivas hijas de un Empty. Construir con la raíz en el origen y llamar a colocar() al final."""

    def __init__(self, col, nombre, col_texto=None):
        self.col, self.col_texto = col, col_texto or col
        self.raiz = bpy.data.objects.new(nombre, None)
        self.raiz.empty_display_size = 0.25
        col.objects.link(self.raiz)

    def _p(self, o):
        o.parent = self.raiz
        return o

    def caja(self, n, c, d, mat, bisel=0.01, rot=None):
        o = iso.caja(self.col, n, c, d, mat, bisel)
        if rot:
            o.rotation_euler = rot
        return self._p(o)

    def cil(self, n, c, r, largo, mat, rot=(0, 0, 0), lados=20):
        return self._p(iso.cilindro(self.col, n, c, r, largo, mat, rot, lados))

    def toro(self, n, c, R, r, mat, rot=(0, 0, 0)):
        return self._p(iso.toro(self.col, n, c, R, r, mat, rot))

    def esfera(self, n, c, r, mat, escala=(1, 1, 1), sub=2, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=c, rotation=rot)
        o = bpy.context.active_object
        o.name, o.scale = n, escala
        bpy.ops.object.shade_smooth()
        o.data.materials.append(mat)
        return self._p(iso._al(o, self.col))

    def texto(self, n, cuerpo, c, tam, mat, rot=(PI / 2, 0, 0), tipo="mono", alin="CENTER"):
        return self._p(texto(self.col_texto, n, cuerpo, c, tam, mat, rot, tipo, alin=alin))

    def hijo(self, pieza, pos=(0, 0, 0), rot_z=0.0):
        pieza.raiz.location, pieza.raiz.rotation_euler = pos, (0, 0, rot_z)
        pieza.raiz.parent = self.raiz
        return pieza

    def colocar(self, pos, muro="y", rot_z=None):
        self.raiz.location = pos
        self.raiz.rotation_euler = (0, 0, ROT_MURO[muro] if rot_z is None else rot_z)
        return self

    def a_mundo(self, local):
        """Posición de un punto local una vez colocada la pieza (para luces y puntos de interés)."""
        r = self.raiz
        m = Matrix.Translation(r.location) @ Matrix.Rotation(r.rotation_euler.z, 4, "Z")
        return tuple(m @ Vector(local))


ROT_EJE = {"x": (0, PI / 2, 0), "y": (PI / 2, 0, 0), "z": (0, 0, 0)}


def _eje_de(a, b):
    d = [abs(b[i] - a[i]) for i in range(3)]
    return "xyz"[d.index(max(d))]


# --- Componentes ------------------------------------------------------------
def emblema_sia(col, mat, tam=0.6, nombre="emblema_SIA"):
    """Símbolo provisional de SIA: tres nodos unidos alrededor de un vacío central (marcas.md §1)."""
    p = Pieza(col, nombre)
    R, rn, g = tam * 0.36, tam * 0.13, tam * 0.05
    pts = [(R * math.cos(a), R * math.sin(a)) for a in (PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3)]
    for i, (x, z) in enumerate(pts):
        p.cil(f"{nombre}_nodo", (x, -g / 2, z), rn, g, mat, rot=ROT_EJE["y"])
        x2, z2 = pts[(i + 1) % 3]
        largo = math.hypot(x2 - x, z2 - z) - 2 * rn
        p.caja(f"{nombre}_enlace", ((x + x2) / 2, -g / 2, (z + z2) / 2), (largo, g * 0.8, rn * 0.45), mat, 0,
               rot=(0, -math.atan2(z2 - z, x2 - x), 0))
    return p


def placa(col, M, cuerpo, ancho, alto, fondo="pintura_crema", tinta="carbon", tam=None, nombre="placa", col_texto=None):
    """Placa atornillada con texto; centro en z = 0 local."""
    p = Pieza(col, nombre, col_texto)
    p.caja(f"{nombre}_chapa", (0, -0.012, 0), (ancho, 0.024, alto), M[fondo], 0.006)
    for sx in (-1, 1):
        for sz in (-1, 1):
            p.cil(f"{nombre}_remache", (sx * (ancho / 2 - 0.04), -0.026, sz * (alto / 2 - 0.04)), 0.012, 0.01,
                  M["laton"], rot=ROT_EJE["y"], lados=8)
    p.texto(f"{nombre}_texto", cuerpo, (0, -0.027, 0), tam or alto * 0.42, M[tinta])
    return p


def cartel_p08(col, M, nombre="cartel_P08", col_texto=None):
    """Cartel de propaganda P08 (marcas.md §2): papel 1,0 x 1,4 m sobre marco de hierro; centro en z = 0."""
    p = Pieza(col, nombre, col_texto)
    w, h = 1.0, 1.4
    p.caja(f"{nombre}_marco", (0, -0.015, 0), (w + 0.08, 0.03, h + 0.08), M["hierro"], 0.008)
    p.caja(f"{nombre}_papel", (0, -0.034, 0), (w, 0.008, h), M["papel"], 0)
    p.caja(f"{nombre}_cabecera", (0, -0.04, h / 2 - 0.2), (w, 0.006, 0.4), M["pintura_sia"], 0)
    p.hijo(emblema_sia(col, M["pintura_marfil"], 0.3, f"{nombre}_emblema"), (-0.3, -0.043, h / 2 - 0.2))
    p.texto(f"{nombre}_marca", "SIA", (0.12, -0.046, h / 2 - 0.2), 0.2, M["marfil"], tipo="inter")
    p.texto(f"{nombre}_lema", "LA ABUNDANCIA\nCOMIENZA\nCON EL ORDEN.", (0, -0.04, 0.02), 0.115, M["carbon"], tipo="inter")
    p.caja(f"{nombre}_franja", (0, -0.04, -h / 2 + 0.2), (w * 0.8, 0.006, 0.02), M["pintura_sia"], 0)
    p.texto(f"{nombre}_pie", "RED DE ABASTECIMIENTO", (0, -0.04, -h / 2 + 0.12), 0.05, M["carbon"])
    p.texto(f"{nombre}_codigo", "P08", (w / 2 - 0.1, -0.04, -h / 2 + 0.05), 0.04, M["carbon"])
    # esquina rasgada y doblada: humedad
    p.caja(f"{nombre}_rasgado", (-w / 2 + 0.08, -0.05, -h / 2 + 0.06), (0.2, 0.006, 0.16), M["papel"], 0,
           rot=(0.5, 0, 0.6))
    return p


def lampara_jaula(col, M, nombre="lampara"):
    """Aplique con jaula. Montado en y = 0; el bulbo queda en LAMPARA_BULBO (local)."""
    p = Pieza(col, nombre)
    p.caja(f"{nombre}_base", (0, -0.02, 0), (0.18, 0.04, 0.18), M["laton"], 0.01)
    p.caja(f"{nombre}_brazo", (0, -0.17, 0.05), (0.05, 0.27, 0.05), M["hierro"], 0.005)
    p.cil(f"{nombre}_pantalla", (0, -0.32, 0.06), 0.14, 0.05, M["laton"])
    p.esfera(f"{nombre}_bulbo", LAMPARA_BULBO, 0.075, M["lampara"])
    for z in (-0.04, -0.12):
        p.toro(f"{nombre}_aro", (0, -0.32, z), 0.11, 0.007, M["hierro"])
    for a in range(4):
        x, y = 0.11 * math.cos(a * PI / 2 + PI / 4), -0.32 + 0.11 * math.sin(a * PI / 2 + PI / 4)
        p.caja(f"{nombre}_varilla", (x, y, -0.04), (0.012, 0.012, 0.2), M["hierro"], 0)
    return p


LAMPARA_BULBO = (0, -0.32, -0.04)


def manometro(col, M, r=0.14, angulo=0.6, nombre="manometro"):
    """Medidor de presión; centro de la esfera en el origen, mirando a -y."""
    p = Pieza(col, nombre)
    p.cil(f"{nombre}_caja", (0, -0.03, 0), r, 0.06, M["hierro"], rot=ROT_EJE["y"])
    p.toro(f"{nombre}_aro", (0, -0.06, 0), r, r * 0.14, M["laton"], rot=ROT_EJE["y"])
    p.cil(f"{nombre}_esfera", (0, -0.062, 0), r * 0.86, 0.004, M["marfil"], rot=ROT_EJE["y"])
    p.caja(f"{nombre}_zona_roja", (r * 0.45, -0.066, r * 0.45), (r * 0.35, 0.002, r * 0.08), M["rojo"], 0,
           rot=(0, -PI / 4, 0))
    p.caja(f"{nombre}_aguja", (0, -0.068, 0), (r * 1.3, 0.004, r * 0.08), M["carbon"], 0, rot=(0, angulo, 0))
    p.cil(f"{nombre}_eje", (0, -0.07, 0), r * 0.1, 0.01, M["laton"], rot=ROT_EJE["y"], lados=10)
    return p


def valvula_volante(col, M, r=0.24, nombre="valvula"):
    """Válvula de compuerta sobre tubo vertical; volante en el plano del muro, centro a 0,3 m del muro."""
    p = Pieza(col, nombre)
    p.cil(f"{nombre}_cuerpo", (0, -0.12, 0), 0.12, 0.34, M["laton"])
    for z in (-0.17, 0.17):
        p.cil(f"{nombre}_brida", (0, -0.12, z), 0.15, 0.04, M["hierro"])
    p.cil(f"{nombre}_vastago", (0, -0.25, 0), 0.025, 0.2, M["acero"], rot=ROT_EJE["y"], lados=10)
    p.toro(f"{nombre}_volante", (0, -0.33, 0), r, 0.025, M["hierro"], rot=ROT_EJE["y"])
    for a in range(3):
        p.caja(f"{nombre}_radio", (0, -0.33, 0), (2 * r, 0.02, 0.025), M["hierro"], 0, rot=(0, a * PI / 3, 0))
    p.cil(f"{nombre}_cubo", (0, -0.34, 0), 0.04, 0.04, M["laton"], rot=ROT_EJE["y"], lados=12)
    p.caja(f"{nombre}_etiqueta", (0.2, -0.24, -0.3), (0.16, 0.006, 0.07), M["ambar_pintura"], 0.002)
    return p


def tuberia(p, mat, puntos, r=0.08, bridas=1.6, nombre="tubo", mat_brida=None):
    """Recorrido de tubos rectos entre puntos (ejes x/y/z) con codos y bridas cada `bridas` m. Añade a la Pieza p."""
    mb = mat_brida or mat
    for a, b in zip(puntos, puntos[1:]):
        e = _eje_de(a, b)
        i = "xyz".index(e)
        largo = abs(b[i] - a[i])
        c = tuple((a[k] + b[k]) / 2 for k in range(3))
        p.cil(nombre, c, r, largo, mat, rot=ROT_EJE[e])
        n = max(1, int(largo // bridas))
        for k in range(n + 1):
            q = list(a)
            q[i] = a[i] + (b[i] - a[i]) * k / n
            p.cil(f"{nombre}_brida", tuple(q), r * 1.4, 0.05, mb, rot=ROT_EJE[e])
    for q in puntos[1:-1]:
        p.esfera(f"{nombre}_codo", q, r * 1.25, mat)


def caja_etiquetada(p, M, centro, dims, tipo, rnd, caras=("-y",), nombre="caja"):
    """Caja de suministros normalizada. tipo: racion | agua | sia | oxido. Añade a la Pieza p."""
    cuerpo = {"racion": "pintura_sia", "agua": "acero", "sia": "pintura_crema", "oxido": "oxido"}[tipo]
    x, y, z = centro
    dx, dy, dz = dims
    p.caja(nombre, centro, dims, M[cuerpo], 0.015)
    for f in (0.18, 0.82):
        p.caja(f"{nombre}_fleje", (x, y, z - dz / 2 + dz * f), (dx + 0.016, dy + 0.016, 0.035), M["hierro"], 0.004)
    if tipo == "oxido":
        return
    codigo = {"racion": f"R24-{rnd.randint(100, 999)}", "agua": "AGUA-01", "sia": f"SIA {rnd.randint(10, 99)}"}[tipo]
    fondo = "agua_etiqueta" if tipo == "agua" else "pintura_crema" if tipo == "racion" else "pintura_sia"
    tinta = "carbon" if tipo != "sia" else "marfil"
    for cara in caras:
        if cara == "-y":
            pos, rot, tam = (x, y - dy / 2 - 0.006, z), (PI / 2, 0, 0), (dx * 0.62, 0.006, dz * 0.28)
        else:
            pos, rot, tam = (x + dx / 2 + 0.006, y, z), (PI / 2, 0, PI / 2), (0.006, dy * 0.62, dz * 0.28)
        p.caja(f"{nombre}_etiqueta", pos, tam, M[fondo], 0.002)
        q = (pos[0] + (0.005 if cara == "+x" else 0), pos[1] - (0.005 if cara == "-y" else 0), pos[2])
        p.texto(f"{nombre}_codigo", codigo, q, min(dz * 0.16, dx * 0.11 if cara == "-y" else dy * 0.11), M[tinta], rot)


def estanteria(col, M, rnd, largo=2.2, niveles=(0.3, 1.1, 1.9), fondo=0.6, alto=2.5, huecos=0.2,
               tipos=("racion", "racion", "agua", "sia", "oxido"), codigo="A-01", nombre="estanteria", col_texto=None):
    """Estantería de hierro arriostrada, llena de cajas etiquetadas (con huecos de saqueo)."""
    p = Pieza(col, nombre, col_texto)
    y0 = -0.15 - fondo / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.caja(f"{nombre}_poste", (sx * (largo / 2 - 0.04), y0 + sy * (fondo / 2 - 0.04), alto / 2), (0.07, 0.07, alto),
                   M["hierro"], 0.005)
    diag = math.hypot(largo, niveles[-1] - niveles[0])
    for s in (-1, 1):   # cruz de San Andrés en la trasera
        p.caja(f"{nombre}_riostra", (0, y0 + fondo / 2 - 0.04, (niveles[0] + niveles[-1]) / 2), (diag, 0.015, 0.04),
               M["hierro"], 0, rot=(0, s * math.atan2(niveles[-1] - niveles[0], largo), 0))
    for z in niveles:
        p.caja(f"{nombre}_balda", (0, y0, z), (largo, fondo, 0.04), M["hierro"], 0.004)
        p.caja(f"{nombre}_larguero", (0, y0 - fondo / 2 + 0.01, z - 0.04), (largo, 0.03, 0.08), M["pintura_sia"], 0.004)
        x = -largo / 2 + 0.1
        while x < largo / 2 - 0.35:
            s = rnd.uniform(0.32, 0.48)
            if rnd.random() > huecos:
                h = min(s * rnd.uniform(0.85, 1.15), 0.62)
                caja_etiquetada(p, M, (x + s / 2, y0 + 0.02, z + 0.02 + h / 2), (s * 0.94, fondo * 0.8, h),
                                rnd.choice(tipos), rnd, nombre=f"{nombre}_caja")
            x += s + rnd.uniform(0.03, 0.1)
    p.hijo(placa(col, M, codigo, 0.3, 0.12, "pintura_marfil", "carbon", nombre=f"{nombre}_placa", col_texto=col_texto),
           (-largo / 2 + 0.25, y0 - fondo / 2 - 0.01, niveles[-1] + 0.35))
    return p


def pilar_muro(col, M, ancho=0.7, fondo=0.45, alto=4.0, codigo=None, nombre="pilar", col_texto=None):
    """Pilastra brutalista adosada: zócalo, fuste con encofrado y ménsula escalonada."""
    p = Pieza(col, nombre, col_texto)
    p.caja(f"{nombre}_fuste", (0, -fondo / 2, alto / 2), (ancho, fondo, alto), M["hormigon"], 0.03)
    p.caja(f"{nombre}_zocalo", (0, -(fondo + 0.07) / 2, 0.2), (ancho + 0.13, fondo + 0.07, 0.4), M["hormigon_liso"], 0.02)
    p.caja(f"{nombre}_mensula_a", (0, -(fondo + 0.12) / 2, alto - 0.55), (ancho + 0.1, fondo + 0.12, 0.25),
           M["hormigon_liso"], 0.02)
    p.caja(f"{nombre}_mensula_b", (0, -(fondo + 0.27) / 2, alto - 0.3), (ancho + 0.22, fondo + 0.27, 0.26),
           M["hormigon_liso"], 0.02)
    if codigo:
        p.texto(f"{nombre}_codigo", codigo, (0, -fondo - 0.003, 2.15), 0.16, M["pintura_marfil"])
        p.caja(f"{nombre}_franja", (0, -fondo - 0.002, 1.95), (ancho * 0.8, 0.004, 0.05), M["ambar_pintura"], 0)
    return p


def puerta_blindada(col, M, ancho=2.0, alto=2.6, apertura=0.45, rotulo="ALMACÉN 03", nombre="puerta", col_texto=None):
    """Portal brutalista profundo con puerta corredera blindada entreabierta.
    El vano (x en ±ancho/2, z en [0, alto]) debe quedar libre en el muro; la hoja se mete en el grueso del muro."""
    p = Pieza(col, nombre, col_texto)
    jamba, sale = 0.45, 0.45
    for s in (-1, 1):
        p.caja(f"{nombre}_jamba", (s * (ancho / 2 + jamba / 2), -sale / 2, (alto + 0.5) / 2), (jamba, sale, alto + 0.5),
               M["hormigon"], 0.03)
        for k in range(5):   # franjas de peligro en la base de las jambas
            p.caja(f"{nombre}_peligro", (s * (ancho / 2 + jamba / 2), -sale - 0.003, 0.1 + k * 0.2), (jamba, 0.006, 0.1),
                   M["ambar_pintura" if k % 2 == 0 else "carbon"], 0)
    p.caja(f"{nombre}_dintel", (0, -(sale + 0.1) / 2, alto + 0.3), (ancho + 2 * jamba + 0.3, sale + 0.1, 0.6),
           M["hormigon_liso"], 0.03)
    for s in (-1, 1):
        p.caja(f"{nombre}_marco_v", (s * (ancho / 2 - 0.06), 0.05, alto / 2), (0.12, 0.14, alto), M["hierro"], 0.01)
    p.caja(f"{nombre}_marco_h", (0, 0.05, alto - 0.06), (ancho, 0.14, 0.12), M["hierro"], 0.01)
    hoja = ancho * (1 - apertura)
    xh = ancho / 2 - hoja / 2
    p.caja(f"{nombre}_hoja", (xh, 0.2, alto / 2 - 0.03), (hoja, 0.12, alto - 0.12), M["acero"], 0.015)
    for z in (0.5, alto / 2, alto - 0.5):
        p.caja(f"{nombre}_refuerzo", (xh, 0.135, z), (hoja - 0.1, 0.02, 0.1), M["hierro"], 0.005)
        for k in range(6):
            p.cil(f"{nombre}_remache", (xh - hoja / 2 + 0.12 + k * (hoja - 0.24) / 5, 0.122, z), 0.018, 0.012,
                  M["hierro"], rot=ROT_EJE["y"], lados=8)
    for k in range(int(alto / 0.25)):   # canto de la hoja con franjas ámbar/carbón
        p.caja(f"{nombre}_canto", (xh - hoja / 2 + 0.04, 0.137, 0.15 + k * 0.25), (0.08, 0.006, 0.125),
               M["ambar_pintura" if k % 2 == 0 else "carbon"], 0)
    p.hijo(placa(col, M, rotulo, 1.3, 0.28, "pintura_sia", "pintura_marfil", 0.15, f"{nombre}_rotulo", col_texto),
           (0.25, -sale - 0.1, alto + 0.3))
    p.hijo(emblema_sia(col, M["pintura_marfil"], 0.4, f"{nombre}_emblema"), (-0.75, -sale - 0.1, alto + 0.3))
    p.hijo(placa(col, M, "M-0341", 0.26, 0.1, "pintura_marfil", "carbon", nombre=f"{nombre}_mantenimiento",
                 col_texto=col_texto), (ancho / 2 + jamba / 2, -sale, 1.55))
    return p


def terminal_sia(col, M, nombre="terminal_SIA", col_texto=None):
    """Quiosco de asistencia SIA: pedestal, consola inclinada, pantalla verde con marco de latón.
    La pantalla queda centrada en TERMINAL_PANTALLA (local)."""
    p = Pieza(col, nombre, col_texto)
    p.caja(f"{nombre}_pedestal", (0, -0.32, 0.5), (0.9, 0.56, 1.0), M["pintura_sia"], 0.02)
    p.caja(f"{nombre}_zocalo", (0, -0.32, 0.05), (0.96, 0.62, 0.1), M["hierro"], 0.01)
    p.caja(f"{nombre}_consola", (0, -0.52, 1.03), (0.86, 0.36, 0.07), M["hierro"], 0.01, rot=(-0.3, 0, 0))
    p.caja(f"{nombre}_teclado", (0, -0.56, 1.07), (0.6, 0.18, 0.03), M["marfil"], 0.004, rot=(-0.3, 0, 0))
    p.caja(f"{nombre}_carcasa", (0, -0.24, 1.47), (0.86, 0.48, 0.74), M["hierro"], 0.03)
    x0, z0 = TERMINAL_PANTALLA[0], TERMINAL_PANTALLA[2]
    p.caja(f"{nombre}_pantalla", TERMINAL_PANTALLA, (0.6, 0.02, 0.44), M["terminal"], 0.004)
    for dz in (-0.25, 0.25):
        p.caja(f"{nombre}_bisel_h", (x0, -0.49, z0 + dz), (0.7, 0.03, 0.06), M["laton"], 0.006)
    for dx in (-0.33, 0.33):
        p.caja(f"{nombre}_bisel_v", (x0 + dx, -0.49, z0), (0.06, 0.03, 0.56), M["laton"], 0.006)
        for dz in (-0.25, 0.25):
            p.cil(f"{nombre}_tornillo", (x0 + dx, -0.508, z0 + dz), 0.016, 0.01, M["acero"], rot=ROT_EJE["y"], lados=8)
    p.texto(f"{nombre}_marca", "SIA", (x0, -0.507, z0 + 0.25), 0.045, M["carbon"], tipo="inter")
    p.hijo(placa(col, M, "ASISTENCIA UNIVERSAL", 0.7, 0.09, "pintura_crema", "carbon", 0.045, f"{nombre}_placa",
                 col_texto), (0, -0.6, 0.85))
    p.hijo(emblema_sia(col, M["pintura_marfil"], 0.3, f"{nombre}_emblema"), (0, -0.6, 0.5))
    for k in range(3):   # rejilla de ventilación lateral
        p.caja(f"{nombre}_rejilla", (0.432, -0.24, 1.35 + k * 0.08), (0.006, 0.3, 0.025), M["carbon"], 0)
    p.cil(f"{nombre}_conducto", (-0.3, -0.06, 2.3), 0.04, 1.6, M["hierro"], lados=12)
    return p


TERMINAL_PANTALLA = (0, -0.49, 1.5)


def tubo_neumatico(col, M, z0=0.9, z1=3.5, nombre="tubo_neumatico", col_texto=None):
    """Tubo de envío por cápsulas (distribución de raciones): receptor con trampilla y tubo hasta el techo."""
    p = Pieza(col, nombre, col_texto)
    p.caja(f"{nombre}_receptor", (0, -0.2, z0), (0.34, 0.34, 0.42), M["hierro"], 0.02)
    p.caja(f"{nombre}_trampilla", (0, -0.375, z0), (0.22, 0.02, 0.24), M["laton"], 0.006)
    p.cil(f"{nombre}_tirador", (0, -0.4, z0 - 0.06), 0.015, 0.14, M["acero"], rot=ROT_EJE["x"], lados=8)
    p.cil(f"{nombre}_tubo", (0, -0.2, (z0 + 0.21 + z1) / 2), 0.075, z1 - z0 - 0.21, M["acero"])
    z = z0 + 0.45
    while z < z1 - 0.1:
        p.cil(f"{nombre}_anillo", (0, -0.2, z), 0.095, 0.05, M["laton"])
        z += 0.4
    p.texto(f"{nombre}_rotulo", "ENVÍO", (0, -0.389, z0 + 0.16), 0.045, M["carbon"])
    return p


def panel_reles(col, M, nombre="panel_reles", col_texto=None):
    """Armario de relés con indicadores y palanca de corte; centro del armario a 1,45 m."""
    p = Pieza(col, nombre, col_texto)
    zc = 1.45
    p.caja(f"{nombre}_armario", (0, -0.13, zc), (0.6, 0.26, 0.9), M["pintura_sia"], 0.015)
    p.caja(f"{nombre}_junta", (0, -0.262, zc), (0.006, 0.004, 0.86), M["carbon"], 0)
    mats = ["indicador", "carbon", "rojo", "carbon", "carbon", "indicador"]
    for i, m in enumerate(mats):
        p.cil(f"{nombre}_piloto", (-0.18 + (i % 3) * 0.12, -0.27, zc + 0.25 - (i // 3) * 0.12), 0.025, 0.02, M[m],
              rot=ROT_EJE["y"], lados=12)
    p.caja(f"{nombre}_palanca_base", (0.36, -0.08, zc - 0.05), (0.1, 0.16, 0.3), M["hierro"], 0.01)
    p.caja(f"{nombre}_palanca", (0.36, -0.2, zc + 0.05), (0.03, 0.03, 0.35), M["rojo"], 0.005, rot=(0.5, 0, 0))
    p.hijo(placa(col, M, "SUB-03", 0.26, 0.08, "pintura_marfil", "carbon", nombre=f"{nombre}_placa", col_texto=col_texto),
           (-0.1, -0.265, zc - 0.25))
    for dx in (-0.15, 0.0, 0.15):
        p.cil(f"{nombre}_conducto", (dx, -0.12, zc + 0.45 + 0.9), 0.025, 1.8, M["hierro"], lados=10)
    return p


def deposito_presion(col, M, rnd, alto=1.5, r=0.4, nombre="deposito", col_texto=None):
    """Depósito de presión exento, remachado, con manómetro y volante. Centro en el origen; frente -y."""
    p = Pieza(col, nombre, col_texto)
    for a in range(3):
        p.caja(f"{nombre}_pata", (0.3 * math.cos(a * 2 * PI / 3), 0.3 * math.sin(a * 2 * PI / 3), 0.15),
               (0.1, 0.1, 0.3), M["hierro"], 0.01)
    p.cil(f"{nombre}_cuerpo", (0, 0, 0.3 + alto / 2), r, alto, M["pintura_sia"], lados=32)
    p.esfera(f"{nombre}_cupula", (0, 0, 0.3 + alto), r, M["pintura_sia"], escala=(1, 1, 0.45), sub=3)
    for z in (0.45, 0.3 + alto / 2, 0.15 + alto):
        p.toro(f"{nombre}_zuncho", (0, 0, z), r + 0.01, 0.022, M["laton"])
    p.hijo(manometro(col, M, 0.12, rnd.uniform(-0.4, 0.9), f"{nombre}_manometro"), (0, -r - 0.01, 0.3 + alto * 0.7))
    p.hijo(placa(col, M, "PRES. 4 BAR", 0.3, 0.09, "pintura_crema", "carbon", nombre=f"{nombre}_placa",
                 col_texto=col_texto), (0, -r - 0.02, 0.3 + alto * 0.4))
    tuberia(p, M["cobre"], [(0, 0, 0.3 + alto + r * 0.4), (0, 0, 0.3 + alto + 0.5)], 0.06, nombre=f"{nombre}_salida",
            mat_brida=M["laton"])
    return p


def rejilla(p, M, centro, tam=0.55, nombre="rejilla"):
    x, y, z = centro
    p.caja(nombre, (x, y, z + 0.005), (tam, tam, 0.01), M["carbon"], 0)
    for k in range(7):
        p.caja(f"{nombre}_barra", (x - tam / 2 + 0.04 + k * (tam - 0.08) / 6, y, z + 0.015), (0.025, tam, 0.02),
               M["hierro"], 0)


def mata(p, M, centro, rnd, n=6, radio=0.35, mat="vegetacion", nombre="mata"):
    for _ in range(n):
        q = (centro[0] + rnd.uniform(-radio, radio), centro[1] + rnd.uniform(-radio, radio), centro[2] + 0.04)
        p.esfera(nombre, q, rnd.uniform(0.1, 0.22), M[mat], escala=(1, 1, rnd.uniform(0.35, 0.6)), sub=1,
                 rot=(0, 0, rnd.uniform(0, PI)))


def helecho(p, M, centro, rnd, n=9, nombre="helecho"):
    for k in range(n):
        a = k * 2 * PI / n + rnd.uniform(-0.2, 0.2)
        largo = rnd.uniform(0.35, 0.6)
        c = (centro[0] + math.cos(a) * largo * 0.4, centro[1] + math.sin(a) * largo * 0.4, centro[2] + 0.12)
        p.caja(nombre, c, (largo, 0.09, 0.01), M["vegetacion"], 0, rot=(0, -rnd.uniform(0.3, 0.7), a))


def enredadera(p, M, arriba, largo, rnd, normal=(0, -1, 0), nombre="enredadera"):
    """Cae desde `arriba` pegada al muro, con hojas."""
    x, y, z = arriba
    paso = 0.09
    for k in range(int(largo / paso)):
        d = 0.03 + 0.01 * math.sin(k * 0.7)
        q = (x + normal[0] * d + rnd.uniform(-0.04, 0.04) * (1 - abs(normal[0])),
             y + normal[1] * d + rnd.uniform(-0.04, 0.04) * (1 - abs(normal[1])), z - k * paso)
        p.esfera(nombre, q, rnd.uniform(0.04, 0.075) * (1 - k * paso / largo * 0.5), M["musgo" if k % 3 else "vegetacion"],
                 sub=1)


def escombros(p, M, centro, rnd, n=6, radio=0.4, nombre="escombro"):
    for _ in range(n):
        s = rnd.uniform(0.06, 0.18)
        q = (centro[0] + rnd.uniform(-radio, radio), centro[1] + rnd.uniform(-radio, radio), s * 0.4)
        p.esfera(nombre, q, s, M["hormigon_liso"], escala=(1, rnd.uniform(0.6, 1.2), 0.6), sub=1,
                 rot=(rnd.uniform(0, 1), rnd.uniform(0, 1), rnd.uniform(0, PI)))


def papeles(p, M, centro, rnd, n=5, radio=0.5, nombre="papel"):
    for _ in range(n):
        q = (centro[0] + rnd.uniform(-radio, radio), centro[1] + rnd.uniform(-radio, radio), 0.004)
        p.caja(nombre, q, (rnd.uniform(0.15, 0.3), rnd.uniform(0.2, 0.3), 0.004), M["papel"], 0,
               rot=(0, 0, rnd.uniform(0, PI)))


# --- Ficha de la biblioteca (al ejecutar este archivo) ----------------------
def _ficha():
    """Todos los componentes con la cámara estándar (escala de juego), cada uno en su colección-asset."""
    raiz = Path(__file__).resolve().parents[2]
    salida = raiz / "docs" / "referencias-visuales" / "biblioteca-industrial"
    salida.mkdir(parents=True, exist_ok=True)
    sc = iso.escena_vacia()
    iso.mundo("#171D1A", 1.0)
    iso.crear_camara()
    M = materiales_v2()
    rnd = random.Random(7)
    luz = iso.coleccion("LUCES")
    iso.luz_base(luz, 3.0)
    iso.luz_puntual(luz, "relleno", (0, 0, 4), 400, "#FFF1DD", 1.0)
    base = Pieza(iso.coleccion("FICHA_BASE"), "ficha_base")
    base.caja("suelo", (0, 0, -0.1), (10.8, 8.8, 0.2), M["hormigon_suelo"], 0)
    base.caja("muro_x", (-5.2, 0, 1.6), (0.4, 8.8, 3.2), M["hormigon"], 0.02)
    base.caja("muro_y_a", (-1.2, 4.2, 1.6), (7.6, 0.4, 3.2), M["hormigon"], 0.02)
    base.caja("muro_y_b", (4.9, 4.2, 1.6), (1.0, 0.4, 3.2), M["hormigon"], 0.02)

    def asset(nombre, crear, pos, muro="y", rot_z=None):
        col = iso.coleccion(f"C_{nombre}")
        crear(col).colocar(pos, muro, rot_z)
        col.asset_mark()

    asset("pilar_muro", lambda c: pilar_muro(c, M, alto=3.2, codigo="A-01"), (-4.4, 4, 0))
    asset("terminal_sia", lambda c: terminal_sia(c, M), (-3.2, 4, 0))
    asset("tubo_neumatico", lambda c: tubo_neumatico(c, M, z1=3.1), (-2.5, 4, 0))
    asset("panel_reles", lambda c: panel_reles(c, M), (-1.7, 4, 0))
    asset("cartel_p08", lambda c: cartel_p08(c, M), (-0.6, 4, 1.6))
    asset("lampara_jaula", lambda c: lampara_jaula(c, M), (0.3, 4, 2.3))
    asset("valvula_volante", lambda c: valvula_volante(c, M), (0.9, 4, 1.2))
    asset("manometro", lambda c: manometro(c, M), (1.6, 4, 1.4))
    asset("puerta_blindada", lambda c: puerta_blindada(c, M, alto=2.6), (3.4, 4, 0))
    asset("estanteria", lambda c: estanteria(c, M, rnd, codigo="B-02"), (-5, -1.2, 0), "x")
    asset("emblema_sia", lambda c: emblema_sia(c, M["pintura_marfil"], 0.6), (-5, 1.6, 2.2), "x")
    asset("deposito_presion", lambda c: deposito_presion(c, M, rnd), (-2.6, 1.2, 0), rot_z=PI / 4)

    col = iso.coleccion("C_caja_etiquetada")
    cajas = Pieza(col, "cajas")
    for i, t in enumerate(("racion", "agua", "sia", "oxido")):
        caja_etiquetada(cajas, M, (-1.0 + i * 0.8, -1.0, 0.3), (0.6, 0.55, 0.6), t, rnd, caras=("-y", "+x"))
    col.asset_mark()
    col = iso.coleccion("C_decadencia")
    dec = Pieza(col, "decadencia")
    rejilla(dec, M, (1.2, 1.4, 0))
    mata(dec, M, (2.6, 1.2, 0), rnd)
    helecho(dec, M, (3.2, -0.6, 0), rnd)
    escombros(dec, M, (-3.0, -3.0, 0), rnd)
    papeles(dec, M, (0.6, -2.6, 0), rnd)
    enredadera(dec, M, (-4.99, -3.2, 3.1), 1.8, rnd, normal=(1, 0, 0))
    col.asset_mark()

    iso.config_render_fondo(sc, int(sys.argv[sys.argv.index("--muestras") + 1]) if "--muestras" in sys.argv else 64)
    sc.render.filepath = str(salida / "ref_biblioteca_v01.png")
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(salida / "biblioteca_industrial_v01.blend"), compress=True)
    print("[biblioteca] listo:", salida)


if __name__ == "__main__":
    _ficha()
