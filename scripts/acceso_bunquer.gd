extends CanvasLayer

signal entrada_solicitada

const Bunquer := preload("res://scripts/bunquer.gd")
const DISTANCIA_AVISO := 18.0
const DURACION_AVISO := 0.19

@onready var _panel: PanelContainer = %Terminal
@onready var _codigo: Label = %Codigo
@onready var _titulo: Label = %Instalacion
@onready var _objetivo: Label = %Objetivo
@onready var _vista: TextureRect = %Vista
@onready var _estado: Label = %Estado
@onready var _testigo: ColorRect = %Testigo
@onready var _boton: Button = %Abrir
@onready var _cortina: ColorRect = $Compuerta
@onready var _material := _cortina.material as ShaderMaterial
@onready var _sonido: AudioStreamPlayer = $SonidoCompuerta

var _visible := false
var _aviso: Tween


func _ready() -> void:
	_boton.pressed.connect(entrada_solicitada.emit)
	set_process_input(false)


func _input(_evento: InputEvent) -> void:
	get_viewport().set_input_as_handled()


func mostrar(bunquer: Bunquer, bloqueo: String) -> void:
	var permitido := bloqueo.is_empty()
	_codigo.text = bunquer.codigo
	_titulo.text = bunquer.titulo.to_upper()
	_objetivo.text = bunquer.objetivo if permitido else bloqueo
	_vista.texture = bunquer.vista
	_estado.text = "Acceso habilitado" if permitido else "Acceso bloqueado"
	var color := Bunquer.COLOR_ACCESO if permitido else Bunquer.COLOR_BLOQUEO
	_estado.add_theme_color_override(&"font_color", color)
	_testigo.color = color
	_boton.text = "%s  ↵" % bunquer.accion
	_boton.accessibility_name = bunquer.accion
	_boton.tooltip_text = "%s con Intro" % bunquer.accion
	_boton.disabled = not permitido
	if _visible:
		return

	_visible = true
	if not _panel.visible:
		_panel.position.x = DISTANCIA_AVISO
		_panel.modulate.a = 0.0
	_panel.show()
	_animar_aviso(true)


func ocultar(inmediato := false) -> void:
	if not _visible:
		return
	_visible = false
	_boton.disabled = true
	if inmediato:
		if _aviso != null and _aviso.is_valid():
			_aviso.kill()
		_panel.hide()
	else:
		_animar_aviso(false)


func cerrar_compuerta() -> void:
	_boton.disabled = true
	_estado.text = "Abriendo compuerta…"
	_cortina.show()
	set_process_input(true)
	_sonido.play()
	await _mover_compuerta(1.0, 0.28)


func indicar_transmision() -> void:
	_boton.disabled = true
	_estado.text = "Transmitiendo señal…"


func abrir_compuerta() -> void:
	await _mover_compuerta(0.0, 0.32)
	_cortina.hide()
	set_process_input(false)


func _animar_aviso(mostrar_aviso: bool) -> void:
	if _aviso != null and _aviso.is_valid():
		_aviso.kill()
	_aviso = create_tween().set_parallel().set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	_aviso.tween_property(_panel, "position:x", 0.0 if mostrar_aviso else DISTANCIA_AVISO, DURACION_AVISO)
	_aviso.tween_property(_panel, "modulate:a", 1.0 if mostrar_aviso else 0.0, DURACION_AVISO)
	if not mostrar_aviso:
		_aviso.chain().tween_callback(_panel.hide)


func _mover_compuerta(cierre: float, duracion: float) -> void:
	var movimiento := create_tween().set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN_OUT)
	movimiento.tween_property(_material, "shader_parameter/cierre", cierre, duracion)
	await movimiento.finished
