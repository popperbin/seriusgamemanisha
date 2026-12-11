extends Node

signal salir

const PROPUESTAS := [
	preload("res://assets/art_rev_01/muestras/confinado_48x56.png"),
	preload("res://assets/art_rev_01/muestras/confinado_56x56.png"),
	preload("res://assets/art_rev_01/muestras/confinado_56x66.png"),
]
const EQUIPO := [
	preload("res://assets/art_rev_01/muestras/mochila.png"),
	preload("res://assets/art_rev_01/muestras/radio.png"),
	preload("res://assets/art_rev_01/muestras/botiquin.png"),
]

@onready var barra: HBoxContainer = $Revision/Lienzo/Barra
@onready var actores: Node2D = $Encuentro/Interfaz/EscenaActores
var muestra := Sprite2D.new()
var botones: Array[Button] = []

func _ready() -> void:
	get_node("Encuentro").process_mode = Node.PROCESS_MODE_DISABLED
	actores.jefe.hide()
	muestra.centered = false
	muestra.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	muestra.position = actores.jefe.position
	actores.add_child(muestra)
	var rotulo := Label.new()
	rotulo.text = "Muestra de reposo"
	barra.add_child(rotulo)
	var grupo := ButtonGroup.new()
	for i in PROPUESTAS.size():
		var tamano: Vector2 = PROPUESTAS[i].get_size()
		var boton := Button.new()
		boton.text = "%d×%d" % [tamano.x, tamano.y]
		boton.toggle_mode = true
		boton.button_group = grupo
		boton.pressed.connect(elegir.bind(i))
		barra.add_child(boton)
		botones.append(boton)
	for textura in EQUIPO:
		var objeto := TextureRect.new()
		objeto.texture = textura
		objeto.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		objeto.custom_minimum_size = Vector2(48, 48)
		objeto.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		objeto.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		objeto.mouse_filter = Control.MOUSE_FILTER_IGNORE
		barra.add_child(objeto)
	var volver := Button.new()
	volver.text = "Volver"
	volver.pressed.connect(_volver)
	barra.add_child(volver)
	elegir(0)

func elegir(indice: int) -> void:
	muestra.texture = PROPUESTAS[indice]
	var tamano := muestra.texture.get_size()
	muestra.offset = Vector2(-tamano.x / 2, -tamano.y)
	botones[indice].button_pressed = true
	botones[indice].grab_focus()

func _volver() -> void:
	if salir.get_connections().is_empty():
		get_tree().quit()
	else:
		salir.emit()

func _unhandled_key_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		_volver()
