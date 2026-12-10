extends Control

const RAIZ := "res://assets/narrativa/"
const FORMAS := ["Medidor de campo", "Folio de guardia", "Receptor de manivela"]
const MENSAJES := ["R01", "H03", "R02", "E01"]
const DOCUMENTOS := ["D01", "D02", "D03"]
const FONDO := Color("#202823")
const PAPEL := Color("#e9dfc3")
const TINTA := Color("#25332d")
const LATON := Color("#dcba77")
const MODOS := {"automatico": "AUTOMÁTICO", "archivo": "ARCHIVO  /  FECHA ILEGIBLE", "desconocida": "SIN IDENTIFICAR", "conversacion": "EN DIRECTO", "documento": "DOCUMENTO"}
var datos: Dictionary
var banco := {}
var emision := "R01"
var indice_linea := 0
var modelo := 0
var seccion := "escucha"
var leidos := {}
var capa: Control


func _ready() -> void:
	var ruta := "res://data/narrativa/mensajes.json"
	if not FileAccess.file_exists(ruta):
		ruta = "res://escaparate/art_nar_01/muestra.json"
	datos = JSON.parse_string(FileAccess.get_file_as_string(ruta))
	for mensaje in datos.mensajes:
		banco[mensaje.id] = mensaje
	dibujar()


func fondo(rect: Rect2, color: Color) -> void:
	var panel := ColorRect.new()
	panel.color = color
	panel.position = rect.position
	panel.size = rect.size
	panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	capa.add_child(panel)


func texto(rect: Rect2, valor: String, puntos: int, color: Color) -> void:
	var rotulo := Label.new()
	rotulo.text = valor
	rotulo.add_theme_font_size_override("font_size", puntos)
	rotulo.add_theme_color_override("font_color", color)
	rotulo.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	rotulo.position = rect.position
	rotulo.size = rect.size
	capa.add_child(rotulo)


func imagen(rect: Rect2, archivo: String, pixel := false) -> void:
	var marco := TextureRect.new()
	marco.texture = load(RAIZ + archivo)
	marco.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	marco.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	marco.texture_filter = TEXTURE_FILTER_NEAREST if pixel else TEXTURE_FILTER_LINEAR
	marco.position = rect.position
	marco.size = rect.size
	capa.add_child(marco)


func boton(rect: Rect2, titulo: String, accion: Callable, activo := false) -> void:
	var b := Button.new()
	b.text = titulo
	b.position = rect.position
	b.size = rect.size
	b.add_theme_font_size_override("font_size", 18)
	var estilo := StyleBoxFlat.new()
	estilo.bg_color = LATON if activo else Color("#38483f")
	b.add_theme_stylebox_override("normal", estilo)
	b.add_theme_color_override("font_color", TINTA if activo else PAPEL)
	b.pressed.connect(accion)
	capa.add_child(b)


func dibujar() -> void:
	if capa:
		remove_child(capa)
		capa.queue_free()
	capa = Control.new()
	add_child(capa)
	fondo(Rect2(0, 0, 1280, 720), FONDO)
	texto(Rect2(42, 16, 290, 36), "SINTONÍA", 28, LATON)
	for i in FORMAS.size():
		boton(Rect2(370 + 292*i, 15, 278, 44), FORMAS[i], cambiar_modelo.bind(i), modelo == i)
	fondo(Rect2(40, 78, 1200, 2), LATON)
	var aparato_x := [40, 867, 40]
	var papel_x := [408, 40, 376]
	var ancho := [832, 797, 864]
	var aparato_ancho := [342, 373, 312]
	var m: Dictionary = banco[emision]
	var linea: Dictionary = m.lineas[indice_linea]
	var voz: Dictionary = datos.emisores[linea.quien]
	var frecuencia := str(voz.frecuencia) if voz.frecuencia != null else "LOCAL"
	fondo(Rect2(aparato_x[modelo], 100, aparato_ancho[modelo], 475), Color("#f4ead9"))
	imagen(Rect2(aparato_x[modelo]+10, 111, aparato_ancho[modelo]-20, 383), "codec/aparato-%d.png" % (modelo + 1))
	texto(Rect2(aparato_x[modelo]+16, 504, aparato_ancho[modelo]-26, 56), FORMAS[modelo], 24, TINTA)
	var x: int = papel_x[modelo]
	var w: int = ancho[modelo]
	var claro := modelo == 1
	var hoja := PAPEL if claro else Color("#2b3b34") if modelo == 0 else Color("#303a3c")
	var tinta := TINTA if claro else PAPEL
	fondo(Rect2(x, 100, w, 475), hoja)
	if seccion == "escucha":
		texto(Rect2(x+24, 107, w-48, 52), "%s    /    %s" % [frecuencia, MODOS[m.tipo]], 20, tinta)
		var dial_y := 185 if modelo != 2 else 503
		fondo(Rect2(x+24, dial_y, w-48, 2), tinta)
		for i in 41:
			fondo(Rect2(x+24+i*(w-52)/40.0, dial_y-8, 2, 14 if i%5==0 else 6), tinta)
		if frecuencia.is_valid_float():
			fondo(Rect2(x+24+clampf(float(frecuencia)/108.0,0,1)*(w-52), dial_y-16, 4, 29), Color("#c47440"))
		var retrato_x := x+w-215 if modelo == 1 else x+24
		var frase_x := x+24 if modelo == 1 else x+235
		var alto := 214 if modelo != 2 else 174
		var ruta: String = {"sia": "instituciones/sia-enlace.png", "utopia": "instituciones/utopia-cuota.png", "ingeniero": "personajes/frente-64.png", "archivo": "documentos/expediente.png"}.get(linea.quien,"")
		fondo(Rect2(retrato_x, alto, 186, 186), PAPEL if ruta != "" else FONDO)
		if ruta != "":
			imagen(Rect2(retrato_x+8, alto+8,170,170),ruta,true)
		else:
			for i in 20:
				var longitud := 13 + ((i * 31 + 19) % 124) if linea.quien == "desconocido" else 12 + int(abs(sin(i*0.5))*62)
				fondo(Rect2(retrato_x + (186-longitud)/2.0, alto + 18 + i*8, longitud, 2), LATON)
		texto(Rect2(frase_x, alto-4, w-265, 53), voz.nombre_visible, 31, tinta)
		texto(Rect2(frase_x, alto+67, w-265, 169), linea.texto, 25, tinta)
		texto(Rect2(x+24, 523, w-48, 38), "%s    ·    %s" % [emision, "SEÑAL INESTABLE" if linea.quien == "desconocido" else "SEÑAL RECIBIDA"], 17, tinta)
		leidos[emision] = true
	else:
		texto(Rect2(x+24, 112, w-48, 55), "Registro de comunicaciones" if seccion == "registro" else "Documentos recuperados", 31, tinta)
		var lista: Array = MENSAJES if seccion == "registro" else DOCUMENTOS
		for i in lista.size():
			var id: String = lista[i]
			var marca := "    ·    leído" if leidos.has(id) else ""
			boton(Rect2(x+24, 187+76*i, w-48, 58), id+"    "+banco[id].titulo+marca, abrir.bind(id))
	boton(Rect2(40, 606, 274, 58), "Registro", navegar.bind("registro"), seccion=="registro")
	boton(Rect2(330, 606, 274, 58), "Documentos", navegar.bind("documentos"), seccion=="documentos")
	boton(Rect2(620, 606, 274, 58), "Escuchar", navegar.bind("escucha"), seccion=="escucha")
	boton(Rect2(910, 606, 330, 58), "Siguiente   ↵", siguiente)
	texto(Rect2(42, 674, 1195, 36), "ESC  ·  Volver al registro                         MATNICHAN   /   Revisión de dispositivo portátil", 16, PAPEL)


func abrir(id: String) -> void:
	emision = id
	indice_linea = 0
	navegar("escucha")


func navegar(destino: String) -> void:
	seccion = destino
	dibujar()


func cambiar_modelo(i: int) -> void:
	modelo = i
	dibujar()


func siguiente() -> void:
	if indice_linea+1 < banco[emision].lineas.size():
		indice_linea += 1
		navegar("escucha")
	else:
		abrir(MENSAJES[(MENSAJES.find(emision)+1)%MENSAJES.size()])


func _unhandled_key_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_accept"):
		siguiente()
	elif event.is_action_pressed("ui_cancel"):
		navegar("registro")
