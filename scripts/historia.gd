extends Control

signal terminado

@export var fragmentos: Array[FragmentoHistoria] = []

@onready var _ilustracion_anterior: TextureRect = %IlustracionAnterior
@onready var _ilustracion: TextureRect = %Ilustracion
@onready var _titulo: Label = %Titulo
@onready var _texto: RichTextLabel = %Texto
@onready var _progreso: Label = %Progreso
@onready var _narrador: AudioStreamPlayer = $Narrador
@onready var _tiempo_lectura: Timer = $TiempoLectura
@onready var _omitir: Button = %Omitir

var _indice := 0
var _terminado := false
var _entrada_fragmento: Tween


func _ready() -> void:
	if fragmentos.is_empty():
		_finalizar()
		return
	_omitir.pressed.connect(_finalizar)
	_narrador.finished.connect(_avanzar)
	_tiempo_lectura.timeout.connect(_avanzar)
	_mostrar_fragmento()


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		_finalizar()


func _mostrar_fragmento() -> void:
	var fragmento := fragmentos[_indice]
	_progreso.text = "%02d / %02d" % [_indice + 1, fragmentos.size()]
	_titulo.text = fragmento.titulo
	_texto.text = fragmento.texto
	_texto.visible_characters = 0
	_ilustracion_anterior.texture = _ilustracion.texture
	_ilustracion_anterior.modulate.a = _ilustracion.modulate.a
	_ilustracion.texture = fragmento.imagen
	_ilustracion.modulate.a = 0.0

	_narrador.stream = fragmento.audio
	if _narrador.stream != null:
		_narrador.play()
	else:
		_tiempo_lectura.start(maxf(4.0, fragmento.texto.length() / 16.0))

	if _entrada_fragmento != null:
		_entrada_fragmento.kill()
	_entrada_fragmento = create_tween().set_parallel()
	_entrada_fragmento.tween_property(_ilustracion_anterior, "modulate:a", 0.0, 0.3)
	_entrada_fragmento.tween_property(_ilustracion, "modulate:a", 1.0, 0.3)
	_entrada_fragmento.tween_property(_texto, "visible_ratio", 1.0, 1.25)


func _avanzar() -> void:
	if _terminado:
		return
	_indice += 1
	if _indice == fragmentos.size():
		_finalizar()
		return
	_mostrar_fragmento()


func _finalizar() -> void:
	if _terminado:
		return
	_terminado = true
	_omitir.disabled = true
	_tiempo_lectura.stop()
	_narrador.stop()
	terminado.emit()
