extends Control
## Prototipo jugable del capítulo 2. Todo el contenido está en data/narrativa/capitulo2.json.
## Los minijuegos y los dados se simulan: el jugador elige el resultado.

const CONFIANZA := ["Recelo", "Distancia", "Trato", "Confianza"]
const ASENTAMIENTOS := {"aislados": "Aislados", "custodios": "Custodios", "recuperadores": "Recuperadores", "restauradores": "Restauradores"}

var datos: Dictionary
var emisores := {}
var mensajes := {}
var valores: Dictionary
var escena := ""

var _titulo: Label
var _texto: VBoxContainer
var _opciones: VBoxContainer
var _estado: Label

func _ready() -> void:
	cargar()
	_construir()
	reiniciar()

func cargar() -> void:
	datos = _json("res://data/narrativa/capitulo2.json")
	var biblioteca := _json("res://data/narrativa/mensajes.json")
	for id in biblioteca.emisores:
		emisores[id] = biblioteca.emisores[id].nombre_visible
	emisores.merge(datos.emisores)
	for m in biblioteca.mensajes:
		mensajes[m.id] = m

func reiniciar() -> void:
	valores = datos.valores.duplicate()
	escena = datos.inicio
	if _titulo:
		_pintar()

func cumple(regla: Dictionary) -> bool:
	for clave in regla.get("si", {}):
		if valores.get(clave, 0) < regla.si[clave]:
			return false
	for clave in regla.get("sin", []):
		if valores.get(clave, 0) != 0:
			return false
	return true

## Cada línea es [quién, texto, regla?] o ["@ID", regla?] (texto de mensajes.json).
func lineas() -> Array:
	var visibles := []
	for l in datos.escenas[escena].lineas:
		var referencia: bool = l[0].begins_with("@")
		var posicion := 1 if referencia else 2
		if l.size() > posicion and not cumple(l[posicion]):
			continue
		if referencia:
			for linea in mensajes[l[0].substr(1)].lineas:
				visibles.append([emisores[linea.quien], linea.texto])
		else:
			visibles.append(["" if l[0] == "" else emisores[l[0]], l[1]])
	return visibles

func opciones() -> Array:
	return datos.escenas[escena].opciones.filter(cumple)

func elegir(opcion: Dictionary) -> void:
	for clave in opcion.get("cambia", {}):
		valores[clave] = valores.get(clave, 0) + opcion.cambia[clave]
	for barra in ["energia", "salud"]:
		valores[barra] = clampf(valores[barra], 0, 100)
	escena = opcion.ir
	if _titulo:
		_pintar()

func _json(ruta: String) -> Dictionary:
	return JSON.parse_string(FileAccess.get_file_as_string(ruta))

func _construir() -> void:
	set_anchors_preset(PRESET_FULL_RECT)
	var fondo := ColorRect.new()
	fondo.color = Color("#171c1a")
	fondo.set_anchors_preset(PRESET_FULL_RECT)
	add_child(fondo)
	var margen := MarginContainer.new()
	margen.set_anchors_preset(PRESET_FULL_RECT)
	for lado in ["left", "right", "top", "bottom"]:
		margen.add_theme_constant_override("margin_" + lado, 24)
	add_child(margen)
	var columna := VBoxContainer.new()
	columna.add_theme_constant_override("separation", 12)
	margen.add_child(columna)
	_titulo = _etiqueta(columna, Color("#c5d9a2"), 24)
	var desplazar := ScrollContainer.new()
	desplazar.size_flags_vertical = SIZE_EXPAND_FILL
	desplazar.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	columna.add_child(desplazar)
	_texto = VBoxContainer.new()
	_texto.size_flags_horizontal = SIZE_EXPAND_FILL
	_texto.add_theme_constant_override("separation", 8)
	desplazar.add_child(_texto)
	_opciones = VBoxContainer.new()
	columna.add_child(_opciones)
	_estado = _etiqueta(columna, Color("#9aa08c"), 14)

func _etiqueta(padre: Node, color: Color, tamano: int) -> Label:
	var etiqueta := Label.new()
	etiqueta.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	etiqueta.add_theme_color_override("font_color", color)
	etiqueta.add_theme_font_size_override("font_size", tamano)
	padre.add_child(etiqueta)
	return etiqueta

func _pintar() -> void:
	var actual: Dictionary = datos.escenas[escena]
	_titulo.text = "%s — %s" % [actual.titulo, actual.lugar]
	for hijo in _texto.get_children() + _opciones.get_children():
		hijo.get_parent().remove_child(hijo)
		hijo.queue_free()
	for linea in lineas():
		if linea[0] == "":
			_etiqueta(_texto, Color("#9fb4b0"), 17).text = linea[1]
		else:
			_etiqueta(_texto, Color("#ece8d8"), 17).text = "%s: %s" % [linea[0], linea[1]]
	for opcion in opciones():
		_boton(("[%s] " % opcion.tipo if opcion.has("tipo") else "") + opcion.texto, elegir.bind(opcion))
	if actual.opciones.is_empty():
		_boton("Fin del capítulo · jugar de nuevo con otras decisiones", reiniciar)
	_opciones.get_child(0).grab_focus()
	var relaciones := []
	for id in ASENTAMIENTOS:
		relaciones.append("%s: %s" % [ASENTAMIENTOS[id], CONFIANZA[clampi(int(valores[id]) + 1, 0, 3)]])
	_estado.text = "Raciones %d · Energía %d · Salud %d\n%s" % [valores.raciones, valores.energia, valores.salud, " · ".join(relaciones)]

func _boton(texto: String, accion: Callable) -> void:
	var boton := Button.new()
	boton.text = texto
	boton.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	boton.alignment = HORIZONTAL_ALIGNMENT_LEFT
	boton.pressed.connect(accion, CONNECT_DEFERRED)
	_opciones.add_child(boton)
