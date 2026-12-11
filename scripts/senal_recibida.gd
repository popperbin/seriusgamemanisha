extends CanvasLayer

signal continuado

const CARACTERES_POR_SEGUNDO := 46.0

var sector: String
var emisor: String
var mensaje: String
var pista: String
var voz: AudioStream

@onready var _continuar: Button = %Continuar
@onready var _mensaje: Label = %Mensaje
@onready var _pista: Label = %Pista
@onready var _voz: AudioStreamPlayer = $VozRadio

var _escritura: Tween


func _ready() -> void:
	%Sector.text = sector
	%Emisor.text = emisor
	_preparar_texto(_mensaje, mensaje)
	_preparar_texto(_pista, pista)
	_pista.visible = not pista.is_empty()
	_continuar.text = "Mostrar completo"
	_continuar.pressed.connect(_confirmar)
	_continuar.grab_focus()

	var duracion_mensaje := mensaje.length() / CARACTERES_POR_SEGUNDO
	if voz != null:
		_voz.stream = voz
		_voz.play()
		duracion_mensaje = voz.get_length()
	_escritura = create_tween()
	_escritura.tween_property(_mensaje, "visible_characters", mensaje.length(), duracion_mensaje)
	if _pista.visible:
		_escritura.tween_interval(0.18)
		_escritura.tween_property(_pista, "visible_characters", pista.length(), pista.length() / CARACTERES_POR_SEGUNDO)
	_escritura.finished.connect(_completar_texto)


func _preparar_texto(etiqueta: Label, texto: String) -> void:
	etiqueta.text = texto
	etiqueta.visible_characters_behavior = TextServer.VC_CHARS_AFTER_SHAPING
	etiqueta.visible_characters = 0


func _completar_texto() -> void:
	_mensaje.visible_characters = -1
	_pista.visible_characters = -1
	_continuar.text = "Continuar"


func _confirmar() -> void:
	if _continuar.disabled:
		return
	if _escritura.is_running():
		_escritura.kill()
		_completar_texto()
		return
	_continuar.disabled = true
	_voz.stop()
	continuado.emit()
	queue_free()
