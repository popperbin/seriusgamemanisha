extends Node2D
## ART-COR-02 · Escena de calibración del almacén (no es parte del juego ni toca su lógica).
## Monta el TileSet y la TileMapLayer desde el atlas, los sprites con orden de profundidad (y-sort), sombras de
## contacto, penumbra ambiental, luces locales, haz de luz de la brecha, partículas y viñeta. Todo compatible con el
## renderer Compatibility. Datos: res://assets/cor02/almacen.json (lo genera tools/arte/cor02.py).
## E: alterna efectos. Con `-- --capturas=carpeta` guarda godot_sin_efectos.png y godot_con_efectos.png y se cierra.

const DATOS := "res://assets/cor02/almacen.json"
const CARPETA := "res://assets/cor02/"
const ESCALA := 4.0
const PENUMBRA := Color(0.74, 0.76, 0.82)  # auditoría PR #9: penumbra suave

var _efectos: Array[CanvasItem] = []
var _penumbra := CanvasModulate.new()
var _rotulo := Label.new()
var _con_efectos := true


func _ready() -> void:
	var d: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(DATOS))
	var mundo := Node2D.new()
	mundo.scale = Vector2(ESCALA, ESCALA)
	mundo.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_child(mundo)
	var capa := _capa_mosaicos(d)
	mundo.add_child(capa)
	var sombras := Node2D.new()
	mundo.add_child(sombras)
	var objetos := Node2D.new()
	objetos.y_sort_enabled = true
	mundo.add_child(objetos)
	for o: Dictionary in d.objetos:
		var s := Sprite2D.new()
		s.texture = load(CARPETA + o.img + ".png")
		s.centered = false
		s.position = Vector2(o.x, o.base)        # el y-sort usa el punto de apoyo
		s.offset = Vector2(0, o.y - o.base)
		objetos.add_child(s)
		if o.sombra > 0:
			sombras.add_child(_sombra(Vector2(o.x + s.texture.get_width() / 2.0, o.base), o.sombra))
		if o.img == "ingeniero":
			s.add_child(_luz(Vector2(12, -16), Color("#f0ebdd"), 0.2, 34.0))  # luz de lectura del personaje
	_haz(mundo, d.haz)
	for l: Dictionary in d.luces:
		var luz := _luz(Vector2(l.x, l.y), Color(l.color), l.energia, l.radio)
		mundo.add_child(luz)
		if l.get("pulso", false):
			var tw := create_tween().set_loops()
			tw.tween_property(luz, "energy", l.energia * 0.35, 0.9).set_trans(Tween.TRANS_SINE)
			tw.tween_property(luz, "energy", l.energia, 0.9).set_trans(Tween.TRANS_SINE)
	for p: Dictionary in d.particulas:
		mundo.add_child(_particulas(p))
	_penumbra.color = PENUMBRA
	add_child(_penumbra)
	_vineta()
	_rotulo.position = Vector2(16, 690)
	_rotulo.add_theme_color_override("font_color", Color("#f0ebdd"))
	var ui := CanvasLayer.new()
	ui.add_child(_rotulo)
	add_child(ui)
	_alternar(true)
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--capturas="):
			_capturar(arg.trim_prefix("--capturas="), capa.tile_set)


func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo and e.keycode == KEY_E:
		_alternar(not _con_efectos)


func _capa_mosaicos(d: Dictionary) -> TileMapLayer:
	var cols := int(d.atlas_columnas)
	var fuente := TileSetAtlasSource.new()
	fuente.texture = load(CARPETA + "tiles_almacen.png")
	fuente.texture_region_size = Vector2i(16, 16)
	for i in int(d.num_mosaicos):
		fuente.create_tile(Vector2i(i % cols, i / cols))
	var ts := TileSet.new()
	ts.tile_size = Vector2i(16, 16)
	ts.add_source(fuente, 0)
	var capa := TileMapLayer.new()
	capa.tile_set = ts
	for y in d.celdas.size():
		for x in d.celdas[y].size():
			var i := int(d.celdas[y][x])
			capa.set_cell(Vector2i(x, y), 0, Vector2i(i % cols, i / cols))
	return capa


func _degradado(colores: PackedColorArray, tam: int) -> GradientTexture2D:
	var g := Gradient.new()
	var pasos := PackedFloat32Array()
	for i in colores.size():
		pasos.append(float(i) / (colores.size() - 1))
	g.offsets = pasos  # sin esto, un tercer color se ignora y la luz forma un rectángulo
	g.colors = colores
	var t := GradientTexture2D.new()
	t.gradient = g
	t.fill = GradientTexture2D.FILL_RADIAL
	t.fill_from = Vector2(0.5, 0.5)
	t.fill_to = Vector2(1.0, 0.5)
	t.width = tam
	t.height = tam
	return t


func _sombra(centro: Vector2, ancho: float) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = _degradado(PackedColorArray([Color(0, 0, 0, 0.6), Color(0, 0, 0, 0)]), 64)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	s.position = centro
	s.scale = Vector2(ancho / 48.0, ancho / 48.0 / 3.0)
	return s


func _luz(pos: Vector2, color: Color, energia: float, radio: float) -> PointLight2D:
	var l := PointLight2D.new()
	l.texture = _degradado(PackedColorArray([Color.WHITE, Color(0.32, 0.32, 0.32), Color.BLACK]), 256)
	l.position = pos
	l.color = color
	l.energy = energia
	l.texture_scale = radio / 128.0
	_efectos.append(l)
	return l


func _haz(mundo: Node2D, puntos: Array) -> void:
	var p := Polygon2D.new()
	var v := PackedVector2Array()
	for q in puntos:
		v.append(Vector2(q[0], q[1]))
	p.polygon = v
	var arriba := Color(0.95, 0.97, 0.9, 0.08)
	var abajo := Color(0.95, 0.97, 0.9, 0.0)
	p.vertex_colors = PackedColorArray([arriba, arriba, abajo, abajo])
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	m.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
	p.material = m
	mundo.add_child(p)
	_efectos.append(p)


func _particulas(p: Dictionary) -> CPUParticles2D:
	var c := CPUParticles2D.new()
	c.position = Vector2(p.x, p.y)
	c.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	c.emission_rect_extents = Vector2(p.ancho, p.alto) / 2.0
	c.preprocess = 6.0
	var desvanecer := Gradient.new()
	match p.tipo:
		"polvo":  # motas suspendidas en el haz de la brecha
			c.amount = 36
			c.lifetime = 7.0
			c.direction = Vector2(1, 0.6)
			c.spread = 40.0
			c.gravity = Vector2(0, 1.5)
			c.initial_velocity_min = 1.0
			c.initial_velocity_max = 4.0
			desvanecer.colors = PackedColorArray([Color(1, 0.97, 0.85, 0), Color(1, 0.97, 0.85, 0.85), Color(1, 0.97, 0.85, 0)])
			desvanecer.offsets = PackedFloat32Array([0.0, 0.5, 1.0])
		"vapor":  # fuga de la válvula del depósito
			c.amount = 18
			c.lifetime = 2.2
			c.direction = Vector2(0.3, -1)
			c.spread = 18.0
			c.gravity = Vector2(2, -6)
			c.initial_velocity_min = 6.0
			c.initial_velocity_max = 10.0
			c.scale_amount_min = 1.0
			c.scale_amount_max = 3.0
			desvanecer.colors = PackedColorArray([Color(0.9, 0.92, 0.88, 0.5), Color(0.9, 0.92, 0.88, 0)])
		_:  # goteo de la tubería sobre el foso
			c.amount = 5
			c.lifetime = 1.4
			c.direction = Vector2(0, 1)
			c.spread = 0.0
			c.gravity = Vector2(0, 60)
			c.initial_velocity_min = 0.0
			c.initial_velocity_max = 0.0
			desvanecer.colors = PackedColorArray([Color("#9cc4cc"), Color(0.61, 0.77, 0.8, 0)])
	c.color_ramp = desvanecer
	_efectos.append(c)
	return c


func _vineta() -> void:
	var capa := CanvasLayer.new()
	var r := ColorRect.new()
	r.set_anchors_preset(Control.PRESET_FULL_RECT)
	r.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var sh := Shader.new()
	sh.code = """shader_type canvas_item;
void fragment() {
	vec2 p = (UV - 0.5) * vec2(1.0, 1.2);
	COLOR = vec4(0.03, 0.04, 0.05, smoothstep(0.48, 0.9, length(p)) * 0.4);
}"""
	var m := ShaderMaterial.new()
	m.shader = sh
	r.material = m
	capa.add_child(r)
	add_child(capa)
	_efectos.append(r)


func _alternar(si: bool) -> void:
	_con_efectos = si
	for n in _efectos:
		n.visible = si
	_penumbra.color = PENUMBRA if si else Color.WHITE
	_rotulo.text = "ART-COR-02 · calibración · efectos: %s (E)" % ("sí" if si else "no")


func _capturar(carpeta: String, tileset: TileSet) -> void:
	DirAccess.make_dir_recursive_absolute(carpeta)
	ResourceSaver.save(tileset, CARPETA + "tileset_almacen.tres")
	_alternar(false)
	await get_tree().create_timer(0.6).timeout
	get_viewport().get_texture().get_image().save_png(carpeta.path_join("godot_sin_efectos.png"))
	_alternar(true)
	await get_tree().create_timer(1.5).timeout
	get_viewport().get_texture().get_image().save_png(carpeta.path_join("godot_con_efectos.png"))
	get_tree().quit()
