"""Estándar isométrico 2:1 de MATNICHAN para Blender (4.5 LTS).

Reutilizable en todos los escenarios: cámara, escala, luz base, materiales,
cuadrícula de calibración y conversión mundo -> píxel. Cada escena (p. ej.
art001_almacen.py) importa este módulo y solo añade su geometría y su luz dominante.

Convenciones (no cambiarlas entre escenarios):
- 1 unidad de Blender = 1 metro. Z hacia arriba. Suelo en z = 0.
- Baldosa de 1 x 1 m = rombo de 128 x 64 px a 1920 x 1080.
- El origen del mundo (0, 0, 0) cae en el píxel ORIGEN_PX (contado desde arriba-izquierda).
"""
import json
import math

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

# --- Contrato visual -------------------------------------------------------
RES_X, RES_Y = 1920, 1080
BALDOSA_PX = (128, 64)          # ancho, alto del rombo de 1 m
ELEVACION = 30.0                # grados sobre el suelo -> sin(30°) = 0,5 = proporción 2:1
AZIMUT = 45.0                   # grados
PX_POR_M = BALDOSA_PX[0] / math.sqrt(2)          # 90,51 px por metro en el plano
ORTHO_SCALE = RES_X / PX_POR_M                   # 21,2132 m = 15 * sqrt(2)
DESPLAZAMIENTO_Y_PX = 128       # sube el encuadre 2 baldosas para dejar sitio a los muros
ORIGEN_PX = (RES_X / 2, RES_Y / 2 + DESPLAZAMIENTO_Y_PX)   # (960, 668)
DIST_CAMARA = 60.0


def hex_lin(h, a=1.0):
    """'#RRGGBB' sRGB -> RGBA lineal (lo que esperan los nodos de Blender)."""
    h = h.lstrip("#")
    def c(v):
        v = int(v, 16) / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (c(h[0:2]), c(h[2:4]), c(h[4:6]), a)


# --- Escena / render -------------------------------------------------------
def escena_vacia():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc.render.resolution_x, sc.render.resolution_y = RES_X, RES_Y
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    # 'Standard' para que los HEX del manual se vean como HEX (AgX los desatura).
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    # Sin fecha/tiempo de render en los PNG: dos ejecuciones dan archivos idénticos.
    for attr in dir(sc.render):
        if attr.startswith("use_stamp_"):
            setattr(sc.render, attr, False)
    return sc


def coleccion(nombre):
    col = bpy.data.collections.get(nombre) or bpy.data.collections.new(nombre)
    if col.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(col)
    return col


def config_render_fondo(sc, muestras=96):
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = muestras
    sc.cycles.use_denoising = True
    sc.cycles.seed = 0
    sc.render.film_transparent = False


def config_render_cuadricula(sc):
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "FLAT"
    sc.display.shading.color_type = "OBJECT"
    sc.render.film_transparent = True


def mundo(color_hex="#171D1A", fuerza=1.0):
    w = bpy.data.worlds.new("MUNDO_ISO")
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = hex_lin(color_hex)
    bg.inputs["Strength"].default_value = fuerza
    bpy.context.scene.world = w


def crear_camara(objetivo=(0.0, 0.0, 0.0)):
    cd = bpy.data.cameras.new("CAM_ISO")
    cd.type = "ORTHO"
    cd.ortho_scale = ORTHO_SCALE
    cd.sensor_fit = "HORIZONTAL"
    cd.shift_y = DESPLAZAMIENTO_Y_PX / RES_X    # shift se mide en fracción del ancho
    cd.clip_start, cd.clip_end = 0.1, 500.0
    cam = bpy.data.objects.new("CAM_ISO", cd)
    e, a = math.radians(ELEVACION), math.radians(AZIMUT)
    atras = Vector((math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e)))
    cam.location = Vector(objetivo) + atras * DIST_CAMARA
    cam.rotation_euler = (math.radians(90 - ELEVACION), 0.0, a)
    bpy.context.scene.collection.objects.link(cam)
    bpy.context.scene.camera = cam
    return cam


def luz_base(col, fuerza=2.5, color="#FFF1DD"):
    """Sol fijo: llega desde arriba-izquierda de la pantalla; sombras hacia abajo-derecha."""
    ld = bpy.data.lights.new("SOL_BASE", "SUN")
    ld.energy = fuerza
    ld.color = hex_lin(color)[:3]
    ld.angle = math.radians(8)                  # sombra suave
    sol = bpy.data.objects.new("SOL_BASE", ld)
    # Dirección de viaje de la luz (mundo): pantalla-izquierda = (-1,-1), fondo = (-1,+1).
    viaje = Vector((1.3, 0.7, 0.0)).normalized()
    viaje.z = -math.tan(math.radians(50))
    sol.rotation_euler = viaje.normalized().to_track_quat("-Z", "Y").to_euler()
    col.objects.link(sol)
    return sol


def luz_puntual(col, nombre, pos, energia, color_hex, radio=0.2):
    ld = bpy.data.lights.new(nombre, "POINT")
    ld.energy, ld.color, ld.shadow_soft_size = energia, hex_lin(color_hex)[:3], radio
    o = bpy.data.objects.new(nombre, ld)
    o.location = pos
    col.objects.link(o)
    return o


# --- Biblioteca de materiales industriales ---------------------------------
def _principled(nombre, base, rough=0.7, metal=0.0, emision=None, fuerza_em=0.0):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = hex_lin(base)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emision:
        p.inputs["Emission Color"].default_value = hex_lin(emision)
        p.inputs["Emission Strength"].default_value = fuerza_em
    return m


def _con_ruido(m, hex_a, hex_b, escala=1.5, detalle=6.0):
    """Mancha procedural (coordenadas de objeto en metros) entre dos colores: desgaste, humedad."""
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    coord = nt.nodes.new("ShaderNodeTexCoord")
    ruido = nt.nodes.new("ShaderNodeTexNoise")
    ruido.inputs["Scale"].default_value = escala
    ruido.inputs["Detail"].default_value = detalle
    rampa = nt.nodes.new("ShaderNodeValToRGB")
    rampa.color_ramp.elements[0].position, rampa.color_ramp.elements[1].position = 0.35, 0.7
    rampa.color_ramp.elements[0].color = hex_lin(hex_a)
    rampa.color_ramp.elements[1].color = hex_lin(hex_b)
    nt.links.new(coord.outputs["Object"], ruido.inputs["Vector"])
    nt.links.new(ruido.outputs["Fac"], rampa.inputs["Fac"])
    nt.links.new(rampa.outputs["Color"], p.inputs["Base Color"])
    return m


def materiales():
    """HEX tomados de docs/direccion-artistica.md §3."""
    M = {
        "hormigon": _con_ruido(_principled("MAT_hormigon", "#85867A", 0.9), "#6E6F65", "#8E8F83", 0.8),
        "hormigon_suelo": _con_ruido(_principled("MAT_hormigon_suelo", "#5E6058", 0.85), "#4A4C45", "#66685F", 0.6),
        "hierro": _principled("MAT_hierro", "#41464A", 0.6, 0.7),
        "acero": _principled("MAT_acero", "#697A73", 0.5, 0.5),
        "laton": _principled("MAT_laton", "#A68B50", 0.35, 1.0),
        "cobre": _principled("MAT_cobre", "#A66A45", 0.4, 1.0),
        "oxido": _con_ruido(_principled("MAT_oxido", "#956449", 0.9, 0.3), "#6B4430", "#956449", 3.0),
        "pintura_sia": _con_ruido(_principled("MAT_pintura_sia", "#526B42", 0.65), "#526B42", "#3E4F33", 2.5),
        "caja_crema": _principled("MAT_caja_crema", "#D6CBB0", 0.85),
        "carbon": _principled("MAT_carbon", "#252A25", 0.95),
        "marfil": _principled("MAT_marfil", "#DDD4B8", 0.4),
        "terminal": _principled("MAT_terminal", "#29362C", 0.3, 0.0, "#A1BF82", 1.2),
        "lampara": _principled("MAT_lampara", "#D7A34D", 0.3, 0.0, "#D7A34D", 12.0),
        "vegetacion": _con_ruido(_principled("MAT_vegetacion", "#646E48", 0.9), "#3F4A2E", "#646E48", 4.0),
        "charco": _principled("MAT_charco", "#252A25", 0.05),
    }
    return M


# --- Primitivas con escala aplicada (coordenadas de objeto = metros) -------
def _al(obj, col):
    for c in obj.users_collection:
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def _aplicar_escala(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)


def caja(col, nombre, centro, dims, mat, bisel=0.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=centro)
    o = bpy.context.active_object
    o.name, o.scale = nombre, dims
    _aplicar_escala(o)
    if bisel:
        b = o.modifiers.new("bisel", "BEVEL")
        b.width, b.segments = bisel, 2
    o.data.materials.append(mat)
    return _al(o, col)


def cilindro(col, nombre, centro, radio, largo, mat, rot=(0, 0, 0), lados=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=lados, radius=radio, depth=largo, location=centro, rotation=rot)
    o = bpy.context.active_object
    o.name = nombre
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return _al(o, col)


def toro(col, nombre, centro, r_mayor, r_menor, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r_mayor, minor_radius=r_menor, location=centro, rotation=rot)
    o = bpy.context.active_object
    o.name = nombre
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return _al(o, col)


# --- Calibración -----------------------------------------------------------
def cuadricula(col, x0, x1, y0, y1, grosor=0.025):
    """Malla de baldosas de 1 m en el suelo + baldosa (0,0)-(1,1) resaltada + humano de 1,75 m."""
    verts, caras = [], []
    nx, ny = x1 - x0, y1 - y0
    for j in range(ny + 1):
        for i in range(nx + 1):
            verts.append((x0 + i, y0 + j, 0.002))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i
            caras.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new("CUADRICULA_1M")
    me.from_pydata(verts, [], caras)
    g = bpy.data.objects.new("CUADRICULA_1M", me)
    w = g.modifiers.new("lineas", "WIREFRAME")
    w.thickness, w.use_replace = grosor, True
    g.color = (0.94, 0.92, 0.87, 1)
    col.objects.link(g)

    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.5, 0.5, 0.001))
    t = _al(bpy.context.active_object, col)
    t.name, t.color = "BALDOSA_REF_0_0", (0.72, 0.29, 0.24, 1)

    bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=1.5, location=(-1.5, -1.5, 0.75))
    h = _al(bpy.context.active_object, col)
    h.name, h.color = "HUMANO_REF_cuerpo", (0.84, 0.64, 0.30, 1)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.125, location=(-1.5, -1.5, 1.625))
    c = _al(bpy.context.active_object, col)
    c.name, c.color = "HUMANO_REF_cabeza", (0.84, 0.64, 0.30, 1)


def mundo_a_px(co):
    """(x, y, z) en metros -> (px, py) en la imagen, contando desde arriba-izquierda."""
    sc = bpy.context.scene
    v = world_to_camera_view(sc, sc.camera, Vector(co))
    return (v.x * RES_X, (1 - v.y) * RES_Y)


def verificar_proyeccion():
    """Autocomprobación: falla si la cámara no produce el rombo 2:1 de 128 x 64 px."""
    p = [mundo_a_px(c) for c in [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]]
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    ancho, alto = max(xs) - min(xs), max(ys) - min(ys)
    assert abs(ancho - BALDOSA_PX[0]) < 0.01 and abs(alto - BALDOSA_PX[1]) < 0.01, (ancho, alto)
    assert abs(p[0][0] - ORIGEN_PX[0]) < 0.01 and abs(p[0][1] - ORIGEN_PX[1]) < 0.01, p[0]
    eje = lambda v: tuple(round(a - b, 3) for a, b in zip(mundo_a_px(v), p[0]))
    info = {
        "baldosa_px": [round(ancho, 3), round(alto, 3)],
        "origen_px": [round(p[0][0], 3), round(p[0][1], 3)],
        "px_por_metro": {"+x": eje((1, 0, 0)), "+y": eje((0, 1, 0)), "+z": eje((0, 0, 1))},
    }
    print("[iso] proyección OK", info)
    return info


def exportar_puntos(ruta, puntos, info):
    """Guarda los píxeles de los puntos de interés para colocar Area2D en Godot."""
    datos = {
        "resolucion": [RES_X, RES_Y],
        "camara": {"tipo": "ORTHO", "ortho_scale": round(ORTHO_SCALE, 4), "elevacion_grados": ELEVACION,
                   "azimut_grados": AZIMUT, "shift_y": round(DESPLAZAMIENTO_Y_PX / RES_X, 6)},
        **info,
        "puntos": {k: [round(c, 1) for c in mundo_a_px(v)] for k, v in puntos.items()},
    }
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


def alpha_over(ruta_fondo, ruta_frente, ruta_salida):
    """Superpone la cuadrícula (RGBA) sobre el fondo para la vista previa de calibración."""
    import numpy as np
    a = bpy.data.images.load(ruta_fondo)
    b = bpy.data.images.load(ruta_frente)
    fa = np.array(a.pixels[:]).reshape(-1, 4)
    fb = np.array(b.pixels[:]).reshape(-1, 4)
    al = fb[:, 3:4] * 0.85
    out = fa.copy()
    out[:, :3] = fb[:, :3] * al + fa[:, :3] * (1 - al)
    out[:, 3] = 1.0
    img = bpy.data.images.new("preview", RES_X, RES_Y, alpha=True)
    img.pixels[:] = out.ravel()
    img.filepath_raw, img.file_format = ruta_salida, "PNG"
    img.save()
    for i in (a, b, img):
        bpy.data.images.remove(i)
