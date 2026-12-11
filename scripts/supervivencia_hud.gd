extends Control

const Supervivencia := preload("res://scripts/supervivencia.gd")
const MEDIDORES := [
	["Salud", Color("#b95d59"), "Salud del cartógrafo."],
	["Hambre", Color("#a77836"), "La barra baja cuando necesitas comer."],
	["Sed", Color("#3d7c97"), "La barra baja cuando necesitas beber."],
	["Infección", Color("#7963a1"), "La barra mide tu resistencia. Al 100 % estás libre de infección."],
]

@onready var _medidores: GridContainer = %Medidores
@onready var _alerta: VBoxContainer = %Alerta
@onready var _aviso: Label = %Aviso
@onready var abrir_mochila: Button = %AbrirMochila

var _barras: Array[ProgressBar] = []


func _ready() -> void:
	for medidor in MEDIDORES:
		_agregar_medidor(medidor[0], medidor[1], medidor[2])


func actualizar(estado: Supervivencia, aviso: String, mostrar_mochila: bool) -> void:
	var valores := [estado.salud, estado.hambre, estado.sed, estado.resistencia]
	for indice in _barras.size():
		_barras[indice].value = roundi(valores[indice])
	if _aviso.text == aviso and abrir_mochila.visible == mostrar_mochila:
		return
	_aviso.text = aviso
	_alerta.visible = not aviso.is_empty()
	abrir_mochila.visible = mostrar_mochila


func _agregar_medidor(titulo: String, color: Color, descripcion: String) -> void:
	var contenedor := VBoxContainer.new()
	contenedor.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	contenedor.add_theme_constant_override(&"separation", 2)
	_medidores.add_child(contenedor)

	var etiqueta := Label.new()
	etiqueta.text = titulo
	etiqueta.add_theme_font_size_override(&"font_size", 15)
	contenedor.add_child(etiqueta)

	var barra := ProgressBar.new()
	barra.custom_minimum_size.y = 16.0
	barra.value = Supervivencia.MAXIMO
	barra.accessibility_name = titulo
	barra.tooltip_text = descripcion
	barra.mouse_filter = Control.MOUSE_FILTER_PASS
	var base := StyleBoxFlat.new()
	base.bg_color = Color("#23312b")
	base.set_corner_radius_all(3)
	var relleno := base.duplicate() as StyleBoxFlat
	relleno.bg_color = color
	barra.add_theme_stylebox_override(&"background", base)
	barra.add_theme_stylebox_override(&"fill", relleno)
	contenedor.add_child(barra)
	_barras.append(barra)
