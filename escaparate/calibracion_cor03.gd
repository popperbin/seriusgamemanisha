extends Node2D
## ART-COR-03 · Escena de calibración del almacén (no es parte del juego ni toca su lógica).
## Flechas: caminar. E: alterna efectos. El mutante amenaza cuando el ingeniero se acerca.
## `-- --demo` recorre solo la sala (para grabar). `-- --capturas=carpeta` guarda las dos capturas y se cierra.
## Datos: res://assets/cor03/almacen.json (lo genera tools/arte/cor03.py).

const CARPETA := "res://assets/cor03/"
const ESCALA := 4.0
const PENUMBRA := Color(0.76, 0.78, 0.84)
const VELOCIDAD := 44.0
const ZONA := Rect2(24, 80, 256, 78)          # por dónde puede caminar en esta prueba
const RUTA: Array[Vector2] = [Vector2(152, 128), Vector2(104, 128), Vector2(104, 96), Vector2(168, 96),
	Vector2(190, 132), Vector2(190, 132), Vector2(152, 128)]

var _efectos: Array[CanvasItem] = []
var _penumbra := CanvasModulate.new()
var _heroe := AnimatedSprite2D.new()
var _sombra_heroe: Sprite2D
var _mutante: AnimatedSprite2D
var _con_efectos := true
var _demo := false
var _tramo := 0
var _espera := 0.6


func _ready() -> void:
	var d: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(CARPETA + "almacen.json"))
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
		var marcos := SpriteFrames.new()
		_animacion(marcos, "default", o.img, int(o.cuadros), o.fps)
		if o.img == "mutante":
			_animacion(marcos, "amenaza", "mutante_amenaza", 1, 1.0)
		var s := AnimatedSprite2D.new()
		s.sprite_frames = marcos
		s.centered = false
		s.position = Vector2(o.x, o.base)        # el y-sort usa el punto de apoyo
		s.offset = Vector2(0, o.y - o.base)
		objetos.add_child(s)
		s.play("default")
		if o.sombra > 0:
			var ancho := marcos.get_frame_texture("default", 0).get_width()
			sombras.add_child(_sombra(Vector2(o.x + ancho / 2.0, o.base - 1), o.sombra))
		if o.img == "mutante":
			_mutante = s

	var marcos_heroe := SpriteFrames.new()
	for dir in ["abajo", "arriba", "lado"]:
		_animacion(marcos_heroe, dir, "ingeniero_" + dir, 4, 8.0)
	_heroe.sprite_frames = marcos_heroe
	_heroe.centered = false
	_heroe.offset = Vector2(-12, -33)
	_heroe.position = Vector2(d.heroe.x + 12, d.heroe.base)
	_heroe.animation = "abajo"
	objetos.add_child(_heroe)
	_heroe.add_child(_luz(Vector2(0, -16), Color("#f0ebdd"), 0.2, 34.0))  # luz de lectura del personaje
	_sombra_heroe = _sombra(_heroe.position, 18)
	sombras.add_child(_sombra_heroe)

	for l: Dictionary in d.luces:
		var luz := _luz(Vector2(l.x, l.y), Color(l.color), l.energia, l.radio)
		mundo.add_child(luz)
		if l.get("pulso", false):
			var tw := create_tween().set_loops()
			tw.tween_property(luz, "energy", l.energia * 0.3, 0.9).set_trans(Tween.TRANS_SINE)
			tw.tween_property(luz, "energy", l.energia, 0.9).set_trans(Tween.TRANS_SINE)
	for p: Dictionary in d.particulas:
		mundo.add_child(_particulas(p))
	_penumbra.color = PENUMBRA
	add_child(_penumbra)
	_vineta()
	_interfaz()
	_alternar(true)
	for arg in OS.get_cmdline_user_args():
		if arg == "--demo":
			_demo = true
		if arg.begins_with("--capturas="):
			_capturar(arg.trim_prefix("--capturas="), capa.tile_set)


func _process(delta: float) -> void:
	var paso := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if _demo:
		paso = Vector2.ZERO
		_espera -= delta
		if _espera <= 0.0 and _tramo < RUTA.size():
			var falta := RUTA[_tramo] - _heroe.position
			if falta.length() < VELOCIDAD * delta:
				_heroe.position = RUTA[_tramo]
				_tramo += 1
				if _tramo == 5:
					_espera = 1.6                 # se detiene ante el mutante
			else:
				paso = falta.normalized()
	if paso != Vector2.ZERO:
		var destino := _heroe.position + paso * VELOCIDAD * delta
		_heroe.position = destino.clamp(ZONA.position, ZONA.end)
		if absf(paso.x) > absf(paso.y):
			_heroe.play("lado")
			_heroe.flip_h = paso.x < 0
		else:
			_heroe.play("abajo" if paso.y > 0 else "arriba")
			_heroe.flip_h = false
	else:
		_heroe.stop()
		_heroe.frame = 0
	_sombra_heroe.position = _heroe.position + Vector2(0, -1)
	var cerca := _heroe.position.distance_to(Vector2(224, 140)) < 46.0
	if cerca != (_mutante.animation == "amenaza"):
		_mutante.play("amenaza" if cerca else "default")


func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo and e.keycode == KEY_E:
		_alternar(not _con_efectos)


func _animacion(marcos: SpriteFrames, nombre: String, base: String, cuadros: int, fps: float) -> void:
	if not marcos.has_animation(nombre):
		marcos.add_animation(nombre)
	marcos.set_animation_speed(nombre, maxf(fps, 1.0))
	for i in cuadros:
		marcos.add_frame(nombre, load("%s%s_%d.png" % [CARPETA, base, i]))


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
	s.texture = _degradado(PackedColorArray([Color(0, 0, 0, 0.75), Color(0, 0, 0, 0)]), 64)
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


func _particulas(p: Dictionary) -> CPUParticles2D:
	var c := CPUParticles2D.new()
	c.position = Vector2(p.x, p.y)
	c.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	c.emission_rect_extents = Vector2(p.ancho, p.alto) / 2.0
	c.preprocess = 6.0
	var desvanecer := Gradient.new()
	if p.tipo == "vapor":  # fuga de la recicladora
		c.amount = 14
		c.lifetime = 2.0
		c.direction = Vector2(-0.3, -1)
		c.spread = 18.0
		c.gravity = Vector2(-2, -6)
		c.initial_velocity_min = 5.0
		c.initial_velocity_max = 9.0
		c.scale_amount_min = 1.0
		c.scale_amount_max = 3.0
		desvanecer.colors = PackedColorArray([Color(0.9, 0.92, 0.88, 0.45), Color(0.9, 0.92, 0.88, 0)])
	else:  # goteo sobre el foso
		c.amount = 4
		c.lifetime = 1.0
		c.direction = Vector2(0, 1)
		c.spread = 0.0
		c.gravity = Vector2(0, 50)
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
	COLOR = vec4(0.03, 0.04, 0.05, smoothstep(0.5, 0.92, length(p)) * 0.35);
}"""
	var m := ShaderMaterial.new()
	m.shader = sh
	r.material = m
	capa.add_child(r)
	add_child(capa)
	_efectos.append(r)


func _interfaz() -> void:
	var capa := CanvasLayer.new()
	capa.layer = 2
	var s := Sprite2D.new()
	s.texture = load(CARPETA + "interfaz.png")
	s.centered = false
	s.scale = Vector2(ESCALA, ESCALA)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	capa.add_child(s)
	add_child(capa)


func _alternar(si: bool) -> void:
	_con_efectos = si
	for n in _efectos:
		n.visible = si
	_penumbra.color = PENUMBRA if si else Color.WHITE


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
