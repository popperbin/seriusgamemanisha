extends Control
## Escaparate de arte y sonido del MVP (no es parte del juego ni toca su lógica).
## Muestra cada fondo con su HUD de ejemplo, efectos y sonido para validar el arte en Godot.
## Flechas o clic: siguiente/anterior. Con `-- --capturas=carpeta` guarda una PNG por pantalla y se cierra.

const PANTALLAS := [
	{id = "titulo", fondo = "res://assets/fondos/pantalla_titulo.png", musica = "res://assets/audio/ambiente/fabrica_bucle.ogg", fx = "polvo"},
	{id = "mapa", fondo = "res://assets/fondos/mapa_exterior.png", sonido = "res://assets/audio/ambiente/estatica_radio.ogg", hud = true, fx = "polvo"},
	{id = "almacen", fondo = "res://assets/fondos/sala_almacen.png", sonido = "res://assets/audio/juego/cartas_barajar.ogg", hud = true, fx = "polvo"},
	{id = "laboratorio", fondo = "res://assets/fondos/sala_laboratorio.png", sonido = "res://assets/audio/juego/acierto.ogg", hud = true, fx = "destello"},
	{id = "contencion", fondo = "res://assets/fondos/sala_contencion.png", sonido = "res://assets/audio/juego/impacto_metal.ogg", hud = true, combate = true, fx = "impacto"},
	{id = "victoria", fondo = "res://assets/fondos/pantalla_victoria.png", musica = "res://assets/audio/musica/victoria.ogg", fx = "destello"},
	{id = "derrota", fondo = "res://assets/fondos/pantalla_derrota.png", sonido = "res://assets/audio/juego/derrota.ogg", fx = "chispas"},
]
const TITULOS := {
	titulo = "MATNICHAN\nÚLTIMA SEÑAL", mapa = "Páramo · Red de abastecimiento SIA", almacen = "Almacén 03",
	laboratorio = "Laboratorio 07", contencion = "Contención 12", victoria = "Señal restablecida", derrota = "Expedición perdida",
}
const BARRAS := [["Agua", "res://assets/parejas/agua.png", Color("#8cd6eb"), 60], ["Comida", "res://assets/parejas/racion.png", Color("#efc27a"), 52],
	["Salud", "res://assets/parejas/botiquin.png", Color("#f0aa91"), 75], ["Energía", "res://assets/ui/energia.png", Color("#c5d9a2"), 40]]

var _i := 0
var _musica := AudioStreamPlayer.new()
var _sfx := AudioStreamPlayer.new()
var _capa: Control


func _ready() -> void:
	theme = load("res://assets/ui/tema_matnichan.tres")
	set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(_musica)
	add_child(_sfx)
	_mostrar()
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--capturas="):
			_capturar(arg.trim_prefix("--capturas="))


func _capturar(carpeta: String) -> void:
	DirAccess.make_dir_recursive_absolute(carpeta)
	for i in PANTALLAS.size():
		_i = i
		_mostrar()
		await get_tree().create_timer(1.3).timeout
		get_viewport().get_texture().get_image().save_png("%s/%02d_%s.png" % [carpeta, i, PANTALLAS[i].id])
	get_tree().quit()


func _mostrar() -> void:
	if _capa:
		_capa.queue_free()
	var p: Dictionary = PANTALLAS[_i]
	_capa = Control.new()
	_capa.set_anchors_preset(Control.PRESET_FULL_RECT)
	_capa.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_capa)
	var fondo := TextureRect.new()
	fondo.texture = load(p.fondo)
	fondo.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	fondo.set_anchors_preset(Control.PRESET_FULL_RECT)
	fondo.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	fondo.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	_capa.add_child(fondo)
	if p.has("fx"):
		_efecto(p.fx)
	if p.get("combate", false):
		_combate()
	if p.get("hud", false):
		_hud()
	_titulo(TITULOS[p.id], p.id == "titulo" or p.id == "victoria" or p.id == "derrota")
	if p.id in ["titulo", "victoria", "derrota"]:
		_botones(["Jugar", "Cómo jugar", "Salir"] if p.id == "titulo" else ["Reiniciar", "Salir"],
				Vector2(1020, 560) if p.id == "derrota" else Vector2(540, 420))
	if p.has("musica"):
		_musica.stream = load(p.musica)
		_musica.play()
	else:
		_musica.stop()
	if p.has("sonido"):
		_sfx.stream = load(p.sonido)
		_sfx.play()


func _efecto(nombre: String) -> void:
	var fx: Node2D = load("res://vfx/%s.tscn" % nombre).instantiate()
	match nombre:
		"polvo":
			fx.position = Vector2(300, 80)
			fx.area = Vector2(680, 420)
		"destello":
			fx.position = Vector2(640, 300)
			fx.auto_liberar = false
		"impacto":
			fx.position = Vector2(900, 430)
			fx.auto_liberar = false
		"chispas":
			fx.position = Vector2(300, 260)
			fx.area = Vector2(680, 420)
	_capa.add_child(fx)


func _combate() -> void:
	var mutante := TextureRect.new()
	mutante.texture = load("res://assets/sprites/combate/mutante.png")
	mutante.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	mutante.position = Vector2(700, 330)
	mutante.size = Vector2(159, 118) * 2
	mutante.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_capa.add_child(mutante)
	var caras := load("res://assets/sprites/combate/dado_caras.png") as Texture2D
	for k in 2:
		var dado := TextureRect.new()
		var atlas := AtlasTexture.new()
		atlas.atlas = caras
		atlas.region = Rect2(k * 32, (3 + k) * 32, 32, 32)
		dado.texture = atlas
		dado.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		dado.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		dado.size = Vector2(64, 64)
		dado.position = Vector2(480 + k * 90, 560)
		_capa.add_child(dado)


func _hud() -> void:
	var panel := PanelContainer.new()
	panel.position = Vector2(24, 24)
	_capa.add_child(panel)
	var filas := VBoxContainer.new()
	panel.add_child(filas)
	for b in BARRAS:
		var fila := HBoxContainer.new()
		var icono := TextureRect.new()
		icono.texture = load(b[1])
		icono.self_modulate = b[2]
		icono.custom_minimum_size = Vector2(28, 28)
		icono.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		icono.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		var etiqueta := Label.new()
		etiqueta.text = b[0]
		etiqueta.custom_minimum_size = Vector2(80, 0)
		var barra := ProgressBar.new()
		barra.value = b[3]
		barra.show_percentage = false
		barra.custom_minimum_size = Vector2(180, 22)
		var relleno := (theme.get_stylebox("fill", "ProgressBar") as StyleBoxFlat).duplicate()
		relleno.bg_color = b[2]
		barra.add_theme_stylebox_override("fill", relleno)
		for n in [icono, etiqueta, barra]:
			fila.add_child(n)
		filas.add_child(fila)
	var radio := TextureRect.new()
	radio.texture = load("res://assets/parejas/radio.png")
	radio.self_modulate = Color("#a1bf82")
	radio.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	radio.size = Vector2(44, 44)
	radio.position = Vector2(1200, 24)
	_capa.add_child(radio)


func _titulo(texto: String, grande: bool) -> void:
	var l := Label.new()
	l.text = texto
	l.add_theme_font_size_override("font_size", 72 if grande else 34)
	l.add_theme_color_override("font_color", Color("#efc27a"))
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.8))
	l.add_theme_constant_override("shadow_offset_x", 3)
	l.add_theme_constant_override("shadow_offset_y", 3)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER if grande else HORIZONTAL_ALIGNMENT_RIGHT
	l.position = Vector2(640 - 300, 110) if grande else Vector2(700, 660)
	l.size = Vector2(600, 0) if grande else Vector2(560, 0)
	_capa.add_child(l)


func _botones(textos: Array, pos: Vector2) -> void:
	var caja := VBoxContainer.new()
	caja.position = pos
	caja.custom_minimum_size = Vector2(200, 0)
	for t in textos:
		var b := Button.new()
		b.text = t
		b.pressed.connect(func(): _sfx.stream = load("res://assets/audio/interfaz/clic.ogg"); _sfx.play())
		caja.add_child(b)
	_capa.add_child(caja)


func _unhandled_input(e: InputEvent) -> void:
	var paso := 0
	if e.is_action_pressed("ui_right") or (e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT):
		paso = 1
	elif e.is_action_pressed("ui_left"):
		paso = -1
	if paso != 0:
		_i = posmod(_i + paso, PANTALLAS.size())
		_mostrar()
