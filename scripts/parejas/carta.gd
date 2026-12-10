extends Area2D

signal seleccionada(carta: Area2D)

enum Estado { OCULTA, ABIERTA, DISTINTA, RECUPERADA }

const COLOR_REVERSO := Color("#a49875")
const COLOR_ERROR := Color("#f5a594")
const COLOR_FONDO_ERROR := Color("#592725")
const COLOR_ACIERTO := Color("#c5d9a2")
const COLOR_DESTELLO := Color("#efc27a")

@export var reverso: Texture2D
@export var posicion_frente := Vector2(0.0, -16.0)

@onready var fondo: Panel = %Fondo
@onready var dibujo: Sprite2D = %Dibujo
@onready var nombre: Label = %Nombre
@onready var marca: Label = %Marca
@onready var marco: Panel = %Marco
@onready var foco_teclado: Button = %FocoTeclado
@onready var _visual: Node2D = $Visual
@onready var _luz_pareja: ColorRect = %LuzPareja
@onready var _material_luz: ShaderMaterial = _luz_pareja.material as ShaderMaterial
@onready var _escala_dibujo := dibujo.scale
@onready var _posicion_reverso := dibujo.position
@onready var _posicion_visual := _visual.position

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
	var distinta := estado == Estado.DISTINTA
	var tinta := COLOR_REVERSO if oculta else _tinta
	var base := Color("#242a24") if oculta else Color("#16201c").lerp(tinta, 0.10)
	var borde := Color("#475145") if oculta else tinta.darkened(0.42)
	if recuperada:
		borde = COLOR_ACIERTO.darkened(0.35)
	elif distinta:
		base = COLOR_FONDO_ERROR
		borde = COLOR_ERROR

	var estilo_fondo := _estilo(base, borde)
	fondo.add_theme_stylebox_override(&"panel", estilo_fondo)
	marco.add_theme_stylebox_override(&"panel", _estilo(Color.TRANSPARENT, Color(borde, 0.40)))
	dibujo.texture = reverso if oculta else _ilustracion
	dibujo.self_modulate = tinta
	dibujo.position = _posicion_reverso if oculta else posicion_frente
	nombre.text = "" if oculta else _titulo
	marca.text = "×" if distinta else ("✓" if recuperada else "")
	marca.add_theme_color_override(&"font_color", COLOR_ERROR if distinta else COLOR_ACIERTO)
	habilitar_seleccion(not recuperada)
	var posicion := get_index() + 1
	foco_teclado.accessibility_name = "Carta %d, boca abajo" % posicion if oculta else _titulo
	if recuperada:
		foco_teclado.accessibility_name = "%s, pareja recuperada" % _titulo
	elif distinta:
		foco_teclado.accessibility_name = "%s, no coincide" % _titulo

	if _animacion and _animacion.is_running():
		_animacion.kill()
	_luz_pareja.hide()
	_visual.position = _posicion_visual
	dibujo.scale = _escala_dibujo
	if estado == Estado.ABIERTA:
		dibujo.scale = _escala_dibujo * Vector2(0.80, 0.94)
		_animacion = create_tween()
		_animacion.tween_property(dibujo, "scale", _escala_dibujo, 0.18).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	elif recuperada:
		estilo_fondo.bg_color = base.lerp(COLOR_DESTELLO, 0.28)
		estilo_fondo.border_color = COLOR_DESTELLO
		_material_luz.set_shader_parameter(&"avance", 0.0)
		_luz_pareja.show()
		_animacion = create_tween().set_parallel()
		_animacion.tween_property(estilo_fondo, "bg_color", base, 0.34)
		_animacion.tween_property(estilo_fondo, "border_color", borde, 0.34)
		_animacion.tween_property(_material_luz, "shader_parameter/avance", 1.0, 0.64)
		_animacion.chain().tween_callback(_luz_pareja.hide)
	elif distinta:
		estilo_fondo.bg_color = base.lerp(COLOR_ERROR, 0.42)
		_animacion = create_tween().set_parallel()
		_animacion.tween_property(estilo_fondo, "bg_color", base, 0.32)
		_animacion.tween_method(_sacudir_visual, 0.0, 1.0, 0.27)


func _sacudir_visual(progreso: float) -> void:
	var desplazamiento := sin(progreso * TAU * 2.0) * 7.0 * (1.0 - progreso)
	_visual.position.x = _posicion_visual.x + desplazamiento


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
