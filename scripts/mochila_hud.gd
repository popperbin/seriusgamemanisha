extends Control

const Mochila := preload("res://scripts/mochila.gd")
const Supervivencia := preload("res://scripts/supervivencia.gd")
const FICHA := preload("res://scenes/ui/ficha_mochila.tscn")
# INT-04: iconografía aprobada de ART-REV-02 (Mateo, 11-dic-2026). Botón a 1×
# (32×32 nativo) y fichas a 2× (64×64), siempre con muestreo NEAREST.
const MOCHILA_NORMAL := preload("res://assets/art_rev_02/inventario/32/mochila.png")
const MOCHILA_ENFOCADA := preload("res://assets/art_rev_02/inventario/32/mochila.png")
const MOCHILA_ABIERTA := preload("res://assets/art_rev_02/inventario/32/mochila_abierta.png")
const ICONO_GENERICO := preload("res://assets/art_rev_02/inventario/64/caja.png")
const ICONOS := {
	&"agua": preload("res://assets/art_rev_02/inventario/64/agua.png"),
	&"barras": preload("res://assets/art_rev_02/inventario/64/barras.png"),
	&"botiquin": preload("res://assets/art_rev_02/inventario/64/botiquin.png"),
	&"inyeccion": preload("res://assets/art_rev_02/inventario/64/inyeccion.png"),
	&"racion": preload("res://assets/art_rev_02/inventario/64/racion.png"),
	&"radio": preload("res://assets/art_rev_02/inventario/64/radio.png"),
	&"tarjeta_bunker_final": preload("res://assets/art_rev_02/inventario/64/tarjeta_bunker_final.png"),
	&"senal_sia": preload("res://assets/art_rev_02/inventario/64/radio.png"),
}
const ACCIONES := {
	&"agua": "Beber",
	&"barras": "Comer",
	&"botiquin": "Curar",
	&"inyeccion": "Aplicar",
	&"racion": "Comer",
}

@export var mochila: Mochila
var supervivencia: Supervivencia

@onready var _boton: Button = %BotonMochila
@onready var _cantidad: Label = %Cantidad
@onready var _panel: PanelContainer = %PanelMochila
@onready var _aviso: Panel = %AvisoMochila
@onready var _vacia: CenterContainer = %Vacia
@onready var _lista: ScrollContainer = %Lista
@onready var _cuadricula: GridContainer = %Objetos

var _uso_pendiente := false
var _pulso_aviso: Tween


func _ready() -> void:
	_boton.toggled.connect(_mostrar)
	_boton.mouse_entered.connect(_actualizar_icono)
	_boton.mouse_exited.connect(_actualizar_icono)
	_boton.focus_entered.connect(_actualizar_icono)
	_boton.focus_exited.connect(_actualizar_icono)
	%Cerrar.pressed.connect(cerrar)
	if mochila != null:
		mochila.contenido_cambiado.connect(_actualizar_contenido)
	_actualizar_contenido()
	_actualizar_icono()


func _unhandled_key_input(evento: InputEvent) -> void:
	if _panel.is_visible_in_tree() and evento.is_action_pressed(&"ui_cancel"):
		get_viewport().set_input_as_handled()
		cerrar()


func cerrar() -> void:
	_boton.set_pressed_no_signal(false)
	_mostrar(false)


func abrir() -> void:
	_boton.button_pressed = true


func esta_abierta() -> bool:
	return _panel.is_visible_in_tree()


func indicar_uso_objeto(pendiente: bool) -> void:
	_uso_pendiente = pendiente
	_actualizar_aviso()


func actualizar_acciones() -> void:
	for ficha in _cuadricula.get_children():
		_configurar_uso(ficha, ficha.get_meta(&"objeto"))


func _mostrar(abierta: bool) -> void:
	_panel.visible = abierta
	_actualizar_icono()
	_actualizar_aviso()
	if abierta:
		_actualizar_contenido()
		_lista.scroll_vertical = 0


func _actualizar_aviso() -> void:
	var mostrar := _uso_pendiente and not _boton.button_pressed
	if mostrar == _aviso.visible:
		return
	_aviso.visible = mostrar
	if _pulso_aviso != null and _pulso_aviso.is_valid():
		_pulso_aviso.kill()
	if mostrar:
		_aviso.modulate.a = 0.32
		_pulso_aviso = create_tween().set_loops().set_trans(Tween.TRANS_SINE)
		_pulso_aviso.tween_property(_aviso, "modulate:a", 1.0, 0.65)
		_pulso_aviso.tween_property(_aviso, "modulate:a", 0.32, 0.65)


func _actualizar_icono() -> void:
	if _boton.button_pressed:
		_boton.icon = MOCHILA_ABIERTA
	elif _boton.is_hovered() or _boton.has_focus():
		_boton.icon = MOCHILA_ENFOCADA
	else:
		_boton.icon = MOCHILA_NORMAL


func _actualizar_contenido() -> void:
	var objetos: Dictionary = mochila.obtener_objetos() if mochila != null else {}
	_cantidad.text = str(objetos.size())
	_boton.accessibility_name = "Mochila, %d objetos" % objetos.size()
	if not _panel.visible:
		return

	_vacia.visible = objetos.is_empty()
	_lista.visible = not objetos.is_empty()
	for ficha in _cuadricula.get_children():
		_cuadricula.remove_child(ficha)
		ficha.queue_free()
	for id in objetos:
		var datos: Dictionary = objetos[id]
		var icono: Texture2D = ICONOS.get(id, datos["icono"])
		var ficha := FICHA.instantiate() as PanelContainer
		ficha.set_meta(&"objeto", id)
		ficha.tooltip_text = datos["nombre"]
		ficha.get_node("Contenido/Nombre").text = datos["nombre"]
		ficha.get_node("Contenido/Icono").texture = icono if icono != null else ICONO_GENERICO
		_cuadricula.add_child(ficha)
		_configurar_uso(ficha, id)
		var usar := ficha.get_node("Contenido/Usar") as Button
		if usar.visible:
			usar.pressed.connect(_usar_objeto.bind(id))


func _configurar_uso(ficha: PanelContainer, id: StringName) -> void:
	var usar := ficha.get_node("Contenido/Usar") as Button
	usar.visible = supervivencia != null and ACCIONES.has(id)
	if not usar.visible:
		return
	var motivo := supervivencia.motivo_para_reservar(id)
	usar.text = ACCIONES[id]
	usar.disabled = not motivo.is_empty()
	usar.tooltip_text = motivo
	usar.accessibility_name = "%s · %s" % [usar.text, ficha.tooltip_text]


func _usar_objeto(id: StringName) -> void:
	if esta_abierta():
		supervivencia.usar(mochila, id)
