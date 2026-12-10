"""Variantes de sala a partir de art001_almacen_v02.blend: misma geometría, otra luz y otros rótulos.
Uso: blender -b docs/referencias-visuales/art-001/art001_almacen_v02.blend --python tools/blender/variantes_salas.py -- SALIDA_DIR [muestras]
Luego: python tools/arte/pixelar.py SALIDA_DIR/sala_<id>_render.png assets/fondos/sala_<id>.png"""
import bpy, sys
args = sys.argv[sys.argv.index("--") + 1:]
salida, muestras = args[0], int(args[1]) if len(args) > 1 else 48

def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

SALAS = {
    "almacen": dict(lampara="#E8B865", relleno="#D7A34D", sol=("#FFE1B8", 2.5), textos={}),
    "laboratorio": dict(lampara="#9FE3D2", relleno="#5FA8B5", sol=("#CFE8F0", 2.0), textos={
        "puerta_rotulo_texto": "LABORATORIO 07", "rotulo_sector_a": "SECTOR L · ANÁLISIS",
        "rotulo_sector_b": "SECTOR M · MUESTRAS", "placa_servicio_texto": "ASISTENCIA · INVESTIGACIÓN", "rotulo_suelo": "07"}),
    "contencion": dict(lampara="#FF5A3C", relleno="#B8322A", sol=("#F0C8C0", 1.2), textos={
        "puerta_rotulo_texto": "CONTENCIÓN 12", "rotulo_sector_a": "SECTOR C · AISLAMIENTO",
        "rotulo_sector_b": "SECTOR D · RESIDUOS", "placa_servicio_texto": "ASISTENCIA · CONTENCIÓN", "rotulo_suelo": "12"}),
}
sc = bpy.context.scene
sc.cycles.samples = muestras
for o in bpy.data.objects:
    if o.type == "FONT":
        o.data["cuerpo_original"] = o.data.body
for nombre, s in SALAS.items():
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            if o.name.startswith("ambar_lampara"):
                o.data.color = lin(s["lampara"])
            elif o.name in ("ambar_relleno", "ambar_pasillo"):
                o.data.color = lin(s["relleno"])
            elif o.name == "SOL_BASE":
                o.data.color, o.data.energy = lin(s["sol"][0]), s["sol"][1]
        elif o.type == "FONT":
            o.data.body = s["textos"].get(o.name, o.data.get("cuerpo_original", o.data.body))
    sc.render.filepath = f"{salida}/sala_{nombre}_render.png"
    bpy.ops.render.render(write_still=True)
    print("[variantes]", nombre, "listo")
