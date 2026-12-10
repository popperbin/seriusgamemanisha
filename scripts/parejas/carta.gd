extends Area2D

signal seleccionada(carta: Area2D)

enum Estado { OCULTA, ABIERTA, DISTINTA, RECUPERADA }

const COLOR_REVERSO := Color("#a49875")
const COLOR_ERROR := Color("#f5a594")
const COLOR_ACIERTO := Color("#c5d9a2")

@export var reverso: Texture2D
@export var posicion_frente := Vector2(0.0, -16.0)

@onready var fondo: Panel = %Fondo
@onready var dibujo: Sprite2D = %Dibujo
@onready var nombre: Label = %Nombre
@onready var marca: Label = %Marca
@onready var marco: Panel = %Marco
@onready var foco_teclado: Button = %FocoTeclado
@onready var _escala_dibujo := dibujo.scale
@onready var _posicion_reverso := dibujo.position

var suministro: int
var estado := Estado.OCULTA
var _titulo: String
var _ilustracion: Texture2D
var _tinta: Color
var _animacion: Tween


func preparar(indice: int, titulo: String, ilustracion: Texture2D, tinta: Color) -> void:
	suministro = indice
	_titulo = titulo
	_ilustracion = ilustracion
	_tinta = tinta
	mostrar(Estado.OCULTA)


func mostrar(nuevo_estado: Estado) -> void:
	estado = nuevo_estado
	var oculta := estado == Estado.OCULTA
	var recuperada := estado == Estado.RECUPERADA
	var tinta := COLOR_REVERSO if oculta else _tinta
	var base := Color("#242a24") if oculta else Color("#16201c").lerp(tinta, 0.10)
	var borde := Color("#475145") if oculta else tinta.darkened(0.42)
	if recuperada:
		borde = COLOR_ACIERTO.darkened(0.35)
	elif estado == Estado.DISTINTA:
		borde = COLOR_ERROR

	fondo.add_theme_stylebox_override(&"panel", _estilo(base, borde))
	marco.add_theme_stylebox_override(&"panel", _estilo(Color.TRANSPARENT, Color(borde, 0.40)))
	dibujo.texture = reverso if oculta else _ilustracion
	dibujo.self_modulate = tinta
	dibujo.position = _posicion_reverso if oculta else posicion_frente
	nombre.text = "" if oculta else _titulo
	marca.text = "✓" if recuperada else ""
	habilitar_seleccion(not recuperada)
	var posicion := get_index() + 1
	foco_teclado.accessibility_name = "Carta %d, boca abajo" % posicion if oculta else _titulo
	if recuperada:
		foco_teclado.accessibility_name = "%s, pareja recuperada" % _titulo

	if _animacion and _animacion.is_running():
		_animacion.kill()
	dibujo.scale = _escala_dibujo
	if estado == Estado.ABIERTA:
		dibujo.scale = _escala_dibujo * Vector2(0.80, 0.94)
		_animacion = create_tween()
		_animacion.tween_property(dibujo, "scale", _escala_dibujo, 0.18).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)


func habilitar_seleccion(habilitada: bool) -> void:
	input_pickable = habilitada
	foco_teclado.disabled = not habilitada


func _al_recibir_clic(_viewport: Node, evento: InputEvent, _forma: int) -> void:
	if evento is InputEventMouseButton and evento.button_index == MOUSE_BUTTON_LEFT and evento.pressed:
		foco_teclado.grab_focus()
		_seleccionar()


func _seleccionar() -> void:
	seleccionada.emit(self)


func _estilo(color_fondo: Color, borde: Color) -> StyleBoxFlat:
	var estilo := StyleBoxFlat.new()
	estilo.bg_color = color_fondo
	estilo.border_color = borde
	estilo.set_border_width_all(1)
	estilo.set_corner_radius_all(8)
	return estilo
