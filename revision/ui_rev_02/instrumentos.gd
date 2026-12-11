extends RefCounted

const CAMPO := preload("res://assets/art_ui_01/campo.tres")
const ARENA := Color("#ddc79a")
const SERVICIO := Color("#a1bf82")

static func placa(fondo: Color, borde: Color, margen: int) -> StyleBoxFlat:
	var estilo := StyleBoxFlat.new()
	estilo.bg_color = fondo
	estilo.border_color = borde
	estilo.set_border_width_all(1)
	estilo.border_width_left = 3
	for lado in [SIDE_LEFT, SIDE_TOP, SIDE_RIGHT, SIDE_BOTTOM]:
		estilo.set_content_margin(lado, margen)
	return estilo

static func tema() -> Theme:
	var tema_campo: Theme = CAMPO.duplicate()
	tema_campo.default_font_size = 22
	tema_campo.set_stylebox("panel", "PanelContainer", placa(Color("#202720"), Color("#778775"), 14))
	for estado in ["normal", "hover", "pressed", "disabled"]:
		var fondo: Color = {"normal": Color("#344035"), "hover": Color("#435341"), "pressed": Color("#283328"), "disabled": Color("#292e29")}[estado]
		tema_campo.set_stylebox(estado, "Button", placa(fondo, SERVICIO if estado == "hover" else Color("#788570"), 7))
	tema_campo.set_font_size("font_size", "Lectura", 18)
	return tema_campo

static func lectura(texto: String) -> Label:
	var etiqueta := Label.new()
	etiqueta.theme_type_variation = &"Lectura"
	etiqueta.text = texto
	return etiqueta

static func ranura(nombre: String, textura: Texture2D) -> Button:
	var control := Button.new()
	control.text = nombre
	control.icon = textura
	control.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	control.add_theme_constant_override("icon_max_width", 32)
	control.alignment = HORIZONTAL_ALIGNMENT_LEFT
	control.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	return control

static func configurar_medidor(barra: ProgressBar) -> void:
	var pista := placa(Color("#1a1f1c"), Color("#899589"), 0)
	var color := SERVICIO
	if barra.value <= 10: color = Color("#ff937f")
	elif barra.value <= 25: color = Color("#fac770")
	barra.custom_minimum_size.y = 14
	barra.add_theme_stylebox_override("background", pista)
	barra.add_theme_stylebox_override("fill", placa(color, color, 0))
