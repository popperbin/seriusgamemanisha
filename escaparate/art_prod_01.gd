extends Node2D
## Muestra artística. 1–3 cambia de escenario, E alterna la luz y Espacio mueve la compuerta.

const DIR := "res://assets/art_prod_01/"
const ROOMS := [
	preload(DIR + "laboratorio.png"),
	preload(DIR + "contencion.png"),
	preload(DIR + "exterior.png"),
]
const LIGHT_MASK := preload(DIR + "mascara_luz.png")
const GATE := preload(DIR + "compuerta_03.png")
const STEAM := preload(DIR + "vapor.png")
const HERO := preload("res://assets/cor03/ingeniero_abajo_0.png")
const NAMES := ["Laboratorio 07", "Contención 12", "Exterior montañoso"]
const KEYS := ["laboratorio", "contencion", "exterior"]

var _world := Node2D.new()
var _room := Node2D.new()
var _lights: Node2D
var _gate: Sprite2D
var _title := Label.new()
var _mode := Label.new()
var _index := 0
var _effects := true
var _moving_gate := false


func _ready() -> void:
	_world.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_child(_world)
	_world.add_child(_room)
	get_viewport().size_changed.connect(_fit)
	_fit()
	var ui := CanvasLayer.new()
	add_child(ui)
	_title.position = Vector2(24, 10)
	_title.add_theme_font_size_override("font_size", 25)
	_title.add_theme_color_override("font_outline_color", Color("#10151a"))
	_title.add_theme_constant_override("outline_size", 5)
	ui.add_child(_title)
	_mode.position = Vector2(25, 43)
	_mode.add_theme_font_size_override("font_size", 16)
	_mode.add_theme_color_override("font_outline_color", Color("#10151a"))
	_mode.add_theme_constant_override("outline_size", 5)
	ui.add_child(_mode)
	_show_room(0)
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--capturas="):
			_capture.call_deferred(arg.trim_prefix("--capturas="))


func _fit() -> void:
	var viewport_size := get_viewport_rect().size
	var factor := minf(viewport_size.x / 320.0, viewport_size.y / 180.0)
	if factor >= 1.0:
		factor = floorf(factor)
	_world.scale = Vector2.ONE * factor
	_world.position = ((viewport_size - Vector2(320, 180) * factor) * 0.5).floor()


func _show_room(index: int) -> void:
	_index = index
	_moving_gate = false
	_world.remove_child(_room)
	_room.queue_free()
	_room = Node2D.new()
	_world.add_child(_room)
	_sprite(ROOMS[index], Vector2.ZERO)
	_gate = null
	_lights = Node2D.new()
	if index == 0:
		_sprite(HERO, Vector2(167, 127))
		_glow(Vector2(132, 81), Color("#68c7b7"), 0.7, 85)
		_glow(Vector2(226, 79), Color("#9fe5cb"), 0.53, 50)
		var vapor := AnimatedSprite2D.new()
		vapor.sprite_frames = SpriteFrames.new()
		for i in range(20):
			var region := AtlasTexture.new()
			region.atlas = STEAM
			region.region = Rect2(25 * i, 0, 25, 25)
			vapor.sprite_frames.add_frame("default", region)
		vapor.sprite_frames.set_animation_speed("default", 16)
		vapor.position = Vector2(154, 55)
		vapor.modulate = Color(0.65, 0.88, 0.83, 0.42)
		_lights.add_child(vapor)
		vapor.play()
	elif index == 1:
		_gate = _sprite(GATE, Vector2(128, 31))
		_gate.hframes = 4
		_sprite(HERO, Vector2(148, 111))
		_glow(Vector2(108, 76), Color("#ef5e4b"), 0.85, 72)
		_glow(Vector2(220, 76), Color("#ef5e4b"), 0.85, 72)
		_glow(Vector2(160, 90), Color("#f5a472"), 0.40, 53)
	else:
		_glow(Vector2(56, 102), Color("#e7ac63"), 0.7, 61)
		_glow(Vector2(233, 84), Color("#88cdd2"), 0.58, 60)
		_glow(Vector2(285, 120), Color("#e78b71"), 0.58, 52)
	_room.add_child(_lights)
	_title.text = NAMES[index]
	_set_effects(_effects)


func _sprite(texture: Texture2D, pos: Vector2) -> Sprite2D:
	var sprite := Sprite2D.new()
	sprite.texture = texture
	sprite.centered = false
	sprite.position = pos
	_room.add_child(sprite)
	return sprite


func _glow(pos: Vector2, color: Color, energy: float, size_px: float) -> void:
	var point := PointLight2D.new()
	point.texture = LIGHT_MASK
	point.texture_scale = size_px / float(LIGHT_MASK.get_width())
	point.position = pos
	point.color = color
	point.energy = energy
	_lights.add_child(point)


func _set_effects(enabled: bool) -> void:
	_effects = enabled
	_lights.visible = enabled
	_mode.text = "%s · 1–3 Escenarios · E Luz%s" % [
		"Con efectos" if enabled else "Sin efectos",
		" · Espacio Compuerta" if _index == 1 else "",
	]


func _move_gate() -> void:
	if _moving_gate:
		return
	if _gate.frame == 3:
		_gate.frame = 0
		return
	_moving_gate = true
	var anim := _gate.create_tween()
	anim.tween_property(_gate, "frame", 1, 0.0)
	anim.tween_interval(0.36)
	anim.tween_property(_gate, "frame", 2, 0.0)
	anim.tween_interval(0.28)
	anim.tween_property(_gate, "frame", 3, 0.0)
	anim.finished.connect(func() -> void: _moving_gate = false)


func _unhandled_key_input(event: InputEvent) -> void:
	var key := event as InputEventKey
	if key == null or not key.pressed or key.echo:
		return
	match key.keycode:
		KEY_1, KEY_2, KEY_3: _show_room(key.keycode - KEY_1)
		KEY_E: _set_effects(not _effects)
		KEY_SPACE:
			if _gate != null:
				_move_gate()


func _capture(directory: String) -> void:
	if DisplayServer.get_name() == "headless":
		push_error("La captura requiere un renderer con salida de video.")
		get_tree().quit(1)
		return
	var err := DirAccess.make_dir_recursive_absolute(directory)
	if err != OK:
		push_error("No se pudo crear la carpeta de capturas: %s" % error_string(err))
		get_tree().quit(1)
		return
	for i in ROOMS.size():
		_show_room(i)
		for enabled in [false, true]:
			_set_effects(enabled)
			await get_tree().create_timer(0.4).timeout
			await RenderingServer.frame_post_draw
			var suffix := "con" if enabled else "sin"
			var path := directory.path_join("%s_%s_efectos.png" % [KEYS[i], suffix])
			err = get_viewport().get_texture().get_image().save_png(path)
			if err != OK:
				push_error("No se pudo guardar %s: %s" % [path, error_string(err)])
				get_tree().quit(1)
				return
	get_tree().quit()
