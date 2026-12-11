extends Node2D

## Reloj local del clip. Antigravity puede suscribirse sin tocar los dados.
signal marca_audio(evento: StringName, cuadro: int)
signal cierre_visual

const JEFE := preload("res://assets/art_rev_01/confinado/confinado.tres")
const HEROE := preload("res://assets/art_rev_01/cartografo/cartografo.tscn")
const SUELO := preload("res://assets/art_prod_01/contencion.png")
var jefe := AnimatedSprite2D.new()
var heroe: AnimatedSprite2D = HEROE.instantiate()
var secuencia: Tween
var pulso := preload("res://scenes/arte/contencion/pulso.gd").new()
var terminal := false
@onready var dados := get_parent().get_parent()
@onready var interfaz: Control = get_parent()


func _ready() -> void:
	get_parent().move_child.call_deferred(self, 1)
	interfaz.get_node("Fondo").hide()
	interfaz.get_node("ParticulasContencion").emitting = false
	var contenido := interfaz.get_node("Margen/Contenido") as VBoxContainer
	contenido.size_flags_vertical = Control.SIZE_EXPAND_FILL
	contenido.add_theme_constant_override("separation", 5)
	contenido.get_node("Titulo").visible = false
	var espacio := Control.new()
	espacio.size_flags_vertical = Control.SIZE_EXPAND_FILL
	espacio.mouse_filter = Control.MOUSE_FILTER_IGNORE
	contenido.add_child(espacio)
	contenido.move_child(espacio, 2)
	for ficha in contenido.get_node("Contrincantes").get_children():
		var fila := HBoxContainer.new()
		ficha.add_child(fila)
		var campos: Node = ficha.get_node("Datos")
		for campo in campos.get_children():
			campo.reparent(fila)
			campo.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			if campo is ProgressBar:
				campo.size_flags_vertical = Control.SIZE_SHRINK_CENTER
			elif campo is Label:
				campo.add_theme_font_size_override("font_size", 24)
		campos.queue_free()
		fila.get_node("Nombre").text = "Ingeniero" if ficha.name == "Jugador" else "Confinado"
	interfaz.get_node("Margen").add_theme_constant_override("margin_bottom", 12)
	interfaz.get_node("Margen").add_theme_constant_override("margin_top", 10)
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	scale = Vector2(4,4)
	jefe.sprite_frames = JEFE
	jefe.centered = false
	jefe.offset = Vector2(-96,-132)
	jefe.scale = Vector2(0.5,0.5)
	add_child(heroe)
	add_child(jefe)
	add_child(pulso)
	jefe.position = Vector2(218,128)
	heroe.position = Vector2(79,128)
	jefe.frame_changed.connect(_cuadro)
	dados.turno_resuelto.connect(_turno)
	dados.terminado.connect(_fin)
	dados.get_node("%Reiniciar").pressed.connect(reiniciar)
	reiniciar()


func reiniciar() -> void:
	terminal = false
	if secuencia: secuencia.kill()
	pulso.restante = 0
	pulso.queue_redraw()
	heroe.position.x = 79
	pose("reposo", "reposo_este")
	queue_redraw()


func pose(nombre: StringName, gesto: StringName) -> void:
	jefe.stop()
	jefe.play(nombre)
	heroe.stop()
	heroe.play(gesto)
	marca_audio.emit(nombre, 0)


func _cuadro() -> void:
	if jefe.animation == &"ataque" and jefe.frame == 1:
		marca_audio.emit(&"contacto", 1)
		pulso.iniciar(Vector2(86,103), false)
	elif jefe.animation == &"derrota" and jefe.frame == 3:
		marca_audio.emit(&"aro_suelo", 3)


func _draw() -> void:
	draw_texture(SUELO, Vector2.ZERO)
	# Rayas incisas y bandeja de metal al pie de la compuerta.
	for grupo in 2:
		for i in 4:
			draw_line(Vector2(170+grupo*7+i,55),Vector2(170+grupo*7+i,59),Color("#b4a590"))
		draw_line(Vector2(169+grupo*7,58),Vector2(174+grupo*7,55),Color("#b4a590"))
	draw_colored_polygon(PackedVector2Array([Vector2(142,117),Vector2(157,117),Vector2(159,121),Vector2(140,121)]),Color("#aaa591"))
	draw_rect(Rect2(143,118,12,2),Color("#535758"))
	draw_rect(Rect2(0,130,320,50),Color("#182020"))
	draw_line(Vector2(0,130),Vector2(320,130),Color("#a7885b"),1)

func _turno(_dj: int, _de: int, impulso: int, dano_jugador: int, dano_enemigo: int) -> void:
	if secuencia: secuencia.kill()
	secuencia = create_tween()
	if impulso:
		secuencia.tween_callback(pose.bind("impulso", "radio"))
		secuencia.tween_callback(pulso.iniciar.bind(Vector2(81,103), true))
		secuencia.tween_interval(0.225)
	if dano_jugador:
		secuencia.tween_callback(pose.bind("preparacion", "reposo_este"))
		secuencia.tween_interval(0.27)
		secuencia.tween_callback(pose.bind("ataque", "sorpresa"))
		secuencia.tween_interval(0.065)
		secuencia.tween_callback(heroe.play.bind("dano"))
		secuencia.tween_interval(0.195)
	elif dano_enemigo:
		secuencia.tween_callback(pose.bind("dano", "interaccion"))
		secuencia.tween_callback(pulso.iniciar.bind(Vector2(207,95), false))
		secuencia.tween_interval(0.255)
	else:
		secuencia.tween_callback(pose.bind("defensa", "sorpresa"))
		secuencia.tween_interval(0.285)
	secuencia.tween_callback(_reposo)


func _reposo() -> void:
	if not terminal:
		pose("reposo", "reposo_este")


func _fin(resultado: String) -> void:
	terminal = true
	if resultado == "abandono" or not secuencia:
		if secuencia: secuencia.kill()
		secuencia = create_tween()
	match resultado:
		"victoria": secuencia.tween_callback(pose.bind("derrota", "victoria"))
		"derrota": secuencia.tween_callback(pose.bind("victoria", "derrota"))
		"abandono":
			secuencia.tween_callback(pose.bind("retirada", "caminar_oeste"))
			secuencia.tween_property(heroe, "position:x", 64.0, 0.4)
			secuencia.tween_callback(heroe.play.bind("reposo_oeste"))
	secuencia.tween_interval(0.5)
	secuencia.tween_callback(cierre_visual.emit)
