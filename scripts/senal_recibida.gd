extends CanvasLayer

## Lectura de una transmisión (Sintonía).
##
## Base visual de Nicolain (terminal con escritura progresiva). INT-04 añade
## lo que traía INT-02: varias líneas por transmisión, aparato, retrato del
## emisor, frecuencia con dial y firma sonora por emisor.

signal continuado
signal linea_mostrada(indice: int, quien: String)

const CARACTERES_POR_SEGUNDO := 46.0
const Catalogo := preload("res://scripts/narrativa/catalogo.gd")
const DIAL := preload("res://scenes/ui/dial.gd")

var sector: String
var emisor: String
var mensaje: String
var pista: String
## Líneas de `mensajes.json` ({quien, texto}). Si está vacío se usa `emisor`/`mensaje`.
var lineas: Array = []
var texto_final := "Continuar"
## Voz grabada de la transmisión (Nicolain); suena al abrirla y se corta al cerrarla.
var voz: AudioStream

@onready var _continuar: Button = %Continuar
@onready var _mensaje: Label = %Mensaje
@onready var _pista: Label = %Pista
@onready var _emisor: Label = %Emisor
@onready var _voz: AudioStreamPlayer = $VozRadio

var _escritura: Tween
var _indice := 0
var _aparato: TextureRect
var _retrato: TextureRect
var _dial: Control
var _frecuencia: Label


func _ready() -> void:
	%Sector.text = sector
	if lineas.is_empty():
		lineas = [{"quien": "", "texto": mensaje, "nombre": emisor}]
	_crear_instrumentos()
	_continuar.pressed.connect(_confirmar)
	_continuar.grab_focus()
	if voz != null:
		_voz.stream = voz
		_voz.play()
	_mostrar_linea(0)


func indice_actual() -> int:
	return _indice


func _crear_instrumentos() -> void:
	var fila := HBoxContainer.new()
	fila.name = "Instrumentos"
	fila.add_theme_constant_override(&"separation", 16)
	_aparato = _imagen(Catalogo.aparato(), 96)
	fila.add_child(_aparato)
	var marco := PanelContainer.new()
	var papel := StyleBoxFlat.new()
	papel.bg_color = Color("#e4d8b8")
	papel.set_content_margin_all(4)
	marco.add_theme_stylebox_override(&"panel", papel)
	_retrato = _imagen(null, 96)
	marco.add_child(_retrato)
	fila.add_child(marco)
	var sintonia := VBoxContainer.new()
	sintonia.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sintonia.alignment = BoxContainer.ALIGNMENT_CENTER
	_frecuencia = Label.new()
	_frecuencia.add_theme_color_override(&"font_color", Color("#efc27a"))
	sintonia.add_child(_frecuencia)
	_dial = DIAL.new()
	_dial.custom_minimum_size = Vector2(0, 24)
	sintonia.add_child(_dial)
	fila.add_child(sintonia)
	var contenido := _emisor.get_parent()
	contenido.add_child(fila)
	contenido.move_child(fila, _emisor.get_index())


func _imagen(textura: Texture2D, lado: int) -> TextureRect:
	var imagen := TextureRect.new()
	imagen.texture = textura
	imagen.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	imagen.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	imagen.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	imagen.custom_minimum_size = Vector2(lado, lado)
	return imagen


func _mostrar_linea(indice: int) -> void:
	_indice = indice
	var linea: Dictionary = lineas[indice]
	var quien: String = linea.get("quien", "")
	var datos: Dictionary = Catalogo.emisor(quien) if not quien.is_empty() else {}
	_emisor.text = linea.get("nombre", datos.get("nombre_visible", emisor))
	var retrato: Texture2D = Catalogo.retrato(quien)
	_retrato.get_parent().visible = retrato != null
	_retrato.texture = retrato
	var frecuencia: String = Catalogo.frecuencia(quien) if not quien.is_empty() else ""
	_frecuencia.text = ("%s MHz" % frecuencia) if not frecuencia.is_empty() else "SIN PORTADORA"
	_dial.frecuencia = frecuencia
	_dial.queue_redraw()
	_preparar_texto(_mensaje, str(linea.get("texto", "")))
	var ultima := indice == lineas.size() - 1
	_preparar_texto(_pista, pista if ultima else "")
	_pista.visible = ultima and not pista.is_empty()
	_continuar.text = "Mostrar completo"
	if _escritura != null and _escritura.is_valid():
		_escritura.kill()
	_escritura = create_tween()
	_escritura.tween_property(_mensaje, "visible_characters", _mensaje.text.length(), _mensaje.text.length() / CARACTERES_POR_SEGUNDO)
	if _pista.visible:
		_escritura.tween_interval(0.18)
		_escritura.tween_property(_pista, "visible_characters", pista.length(), pista.length() / CARACTERES_POR_SEGUNDO)
	_escritura.finished.connect(_completar_texto)
	linea_mostrada.emit(indice, quien)


func _preparar_texto(etiqueta: Label, texto: String) -> void:
	etiqueta.text = texto
	etiqueta.visible_characters_behavior = TextServer.VC_CHARS_AFTER_SHAPING
	etiqueta.visible_characters = 0


func _completar_texto() -> void:
	_mensaje.visible_characters = -1
	_pista.visible_characters = -1
	_continuar.text = "Siguiente" if _indice < lineas.size() - 1 else texto_final


func _confirmar() -> void:
	if _continuar.disabled:
		return
	if _escritura.is_running():
		_escritura.kill()
		_completar_texto()
		return
	if _indice < lineas.size() - 1:
		_mostrar_linea(_indice + 1)
		return
	_continuar.disabled = true
	_voz.stop()
	continuado.emit()
	queue_free()
