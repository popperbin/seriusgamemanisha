extends CanvasLayer

signal menu_solicitado

const EXTERIOR := preload("res://assets/mapa_exterior/panoramico/mapa.png")
const CONTENCION := preload("res://assets/fondos/sala_contencion.png")
const COLOR_VICTORIA := Color("#c5d9a2")
const COLOR_DERROTA := Color("#f5a594")

@export var victoria := true

@onready var _fondo: TextureRect = %Fondo
@onready var _linea: ColorRect = %Linea
@onready var _estado: Label = %Estado
@onready var _titulo: Label = %Titulo
@onready var _relato: Label = %Relato
@onready var _transmision: Label = %Transmision
@onready var _volver: Button = %Volver
@onready var _voz_radio: AudioStreamPlayer = $VozRadio


func _ready() -> void:
	var acento := COLOR_VICTORIA if victoria else COLOR_DERROTA
	_fondo.texture = EXTERIOR if victoria else CONTENCION
	_linea.color = acento
	_estado.add_theme_color_override(&"font_color", acento)
	_transmision.add_theme_color_override(&"font_color", acento)
	if victoria:
		_estado.text = "MISIÓN CUMPLIDA"
		_titulo.text = "Señal restablecida"
		_relato.text = "Llevaste la señal a la Estación SIA y reactivaste su transmisor. Al otro lado de la estática, alguien responde."
		_transmision.text = "«Aquí Refugio 07. Te escuchamos»."
		_voz_radio.play()
	else:
		_estado.text = "PARTIDA PERDIDA"
		_titulo.text = "La estación quedó en silencio"
		_relato.text = "El Confinado te derrotó en el segundo intento. El transmisor de la estación SIA quedó apagado."
		_transmision.hide()
	_volver.grab_focus()


func _volver_al_menu() -> void:
	if _volver.disabled:
		return
	_volver.disabled = true
	_voz_radio.stop()
	if menu_solicitado.has_connections():
		menu_solicitado.emit()
		return

	var ruta: String = ProjectSettings.get_setting("application/run/main_scene")
	var error := get_tree().change_scene_to_file(ruta)
	if error != OK:
		_volver.disabled = false
		_volver.grab_focus()
		push_error("No se pudo volver al menú principal. %s" % error_string(error))
