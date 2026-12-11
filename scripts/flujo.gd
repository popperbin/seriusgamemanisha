extends Node

const CARTOGRAFO := preload("res://assets/art_char_01/cartografo/cartografo.tscn")
const CARTAS := preload("res://scenes/levels/almacen/cartas.tscn")
const PUZZLE := preload("res://scenes/levels/rompecabezas/rompecabezas.tscn")
const DADOS := preload("res://scenes/arte/contencion/encuentro.tscn")
const Mochila := preload("res://scripts/mochila.gd")
var mochila: Mochila
const MAPA := "res://scenes/core/mapa_completo.tscn"
const CAMPO := preload("res://assets/art_ui_01/campo.tres")
const DIAL := preload("res://scenes/ui/dial.gd")
const RETRATOS := {
	"ingeniero": preload("res://assets/narrativa/personajes/frente-64.png"),
	"sia": preload("res://assets/narrativa/instituciones/sia-enlace.png"),
	"modulo_local": preload("res://assets/narrativa/instituciones/sia-enlace.png"),
	"remedios": preload("res://assets/art_ui_01/remedios.png"),
	"aurelio": preload("res://assets/art_ui_01/aurelio.png"),
	"tuerca": preload("res://assets/art_ui_01/tuerca.png"),
	"ivan": preload("res://assets/art_ui_01/ivan.png"),
}
const CONTACTOS := ["Remedios Quispe","Aurelio Paz","Nélida «Tuerca» Rojas","Iván Soto"]
const VOCES := ["remedios","aurelio","tuerca","ivan"]
var biblioteca: Dictionary
var transmisiones := {}
const DOCUMENTOS := ["Registro de distribución 014 · La evacuación oficial ha concluido. SIA solicita mantener el abastecimiento de las instalaciones subterráneas. Número de ocupantes: pendiente de validación.", "Informe 028 · Las estaciones continúan operativas. La comunicación entre regiones fue deshabilitada mediante una orden de aislamiento. Autor de la orden: acceso restringido.", "Protocolo de continuidad biológica · Los organismos han desarrollado una capacidad de adaptación no prevista. Se suspende el traslado a instalaciones civiles. Solicitud de revisión: en espera."]
const NOMBRES := {"almacen": "Almacén", "laboratorio": "Laboratorio", "contencion": "Contención"}
const EstadoPartida := preload("res://scripts/estado.gd")
@onready var estado: EstadoPartida = get_node("/root/Estado")
var mapa: Node2D
var juego: Node
var despedida: CanvasLayer
var panel: PanelContainer
var caja: VBoxContainer
var leidos: Array[int] = []
var recibidos := 0
var pantalla := ""

var audio := preload("res://scripts/audio_partida.gd").new()

func _ready() -> void:
	add_child(audio)
	biblioteca = JSON.parse_string(FileAccess.get_file_as_string("res://data/narrativa/mensajes.json"))
	for mensaje in biblioteca.mensajes:
		transmisiones[mensaje.id] = mensaje
	menu()

func limpiar() -> void:
	if is_instance_valid(despedida):
		despedida.hide()
		despedida.queue_free()
		despedida = null
	for nodo in $Interfaz.get_children():
		$Interfaz.remove_child(nodo)
		nodo.queue_free()
	if mapa:
		mapa.activar_exterior(false)

func abrir(id: String, titulo: String, fondo := "") -> void:
	limpiar()
	pantalla = id
	audio.contexto(id)
	var base := ColorRect.new()
	base.color = Color("#182322")
	base.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	$Interfaz.add_child(base)
	if fondo != "":
		var imagen := TextureRect.new()
		imagen.texture = load("res://assets/art_prod_01/%s.png" % fondo)
		imagen.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		imagen.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
		base.add_child(imagen)
		imagen.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var centro := CenterContainer.new()
	base.add_child(centro)
	centro.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	crear_panel(centro, titulo, 580)

func crear_panel(padre: Node, titulo: String, ancho: int) -> void:
	panel = PanelContainer.new()
	padre.add_child(panel)
	panel.theme = CAMPO
	caja = VBoxContainer.new()
	caja.custom_minimum_size.x = ancho
	caja.add_theme_constant_override("separation", 8)
	panel.add_child(caja)
	var encabezado := etiqueta(titulo)
	encabezado.add_theme_font_size_override("font_size", 26)
	encabezado.modulate = Color("#efc27a")

func etiqueta(texto: String) -> Label:
	var label := Label.new()
	label.text = texto
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	caja.add_child(label)
	return label

func mostrar_gesto(accion: StringName) -> void:
	var espacio := Control.new()
	espacio.custom_minimum_size.y = 80
	espacio.mouse_filter = Control.MOUSE_FILTER_IGNORE
	caja.add_child(espacio)
	var actor: AnimatedSprite2D = CARTOGRAFO.instantiate()
	espacio.add_child(actor)
	actor.scale = Vector2(2, 2)
	actor.position = Vector2(24, 80)
	actor.play(accion)
	if accion == &"radio":
		audio.marca_actor(accion, 0)
	elif accion == &"interaccion":
		actor.frame_changed.connect(func():
			if actor.frame == 2: audio.marca_actor(accion, 2)
		)

func boton(texto: String, accion: Callable, sonido_ui := &"confirmar") -> Button:
	var b := Button.new()
	b.text = texto
	caja.add_child(b)
	b.focus_entered.connect(audio.reproducir_ui.bind(&"foco"))
	b.pressed.connect(audio.reproducir_ui.bind(sonido_ui))
	b.pressed.connect(accion)
	return b

func menu() -> void:
	if mapa:
		mapa.queue_free()
		mapa = null
	abrir("menu", "MATNICHAN", "contencion")
	var titulo := caja.get_child(0) as Label
	titulo.add_theme_font_size_override("font_size", 66)
	etiqueta("ÚLTIMA SEÑAL   /   v0.2").theme_type_variation = &"Lectura"
	var bloque := HBoxContainer.new()
	bloque.add_theme_constant_override("separation", 24)
	caja.add_child(bloque)
	var acciones := VBoxContainer.new()
	acciones.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	acciones.add_theme_constant_override("separation", 8)
	bloque.add_child(acciones)
	var exterior_caja := caja
	caja = acciones
	boton("Jugar", iniciar).grab_focus()
	boton("Cómo jugar", ayuda)
	boton("Archivo de personajes", directorio)
	boton("Sonido y créditos", sonido)
	boton("Muestras de Contención", muestras_contencion)
	boton("Salir", get_tree().quit)
	caja = exterior_caja
	ilustracion(preload("res://assets/narrativa/codec/aparato-1.png"), 190, bloque)

func muestras_contencion() -> void:
	limpiar()
	pantalla = "muestras"
	var revision := preload("res://scenes/arte/contencion/muestras.tscn").instantiate()
	add_child(revision)
	revision.salir.connect(func():
		revision.queue_free()
		menu()
	, CONNECT_ONE_SHOT)

func ayuda() -> void:
	abrir("ayuda", "Cómo jugar")
	etiqueta("Recorre el mapa con las flechas y pulsa E o Intro en el acceso. Completa las instalaciones en orden. Cada entrada cuesta 10 de agua, 8 de comida y 10 de energía. Abandonar conserva ese coste. Una derrota resta 15 de salud. A cero de salud termina la partida. La radio es opcional.")
	boton("Menú", menu).grab_focus()

func iniciar() -> void:
	if mapa:
		mapa.queue_free()
		mapa = null
	estado.reiniciar()
	if mochila:
		mochila.free()
	mochila = Mochila.new()
	add_child(mochila)
	leidos.clear()
	recibidos = 0
	abrir("intro", "Transmisión de emergencia")
	mostrar_gesto("sorpresa")
	etiqueta("Aquí estación central SIA. Si alguien recibe este mensaje, todavía estamos a tiempo. Restablezcan la conexión. No dejen que esta sea nuestra última señal.")
	boton("Omitir transmisión y explorar", exterior).grab_focus()

func exterior() -> void:
	recibidos = estado.completados.size()
	if not mapa:
		mapa = load(MAPA).instantiate()
		add_child(mapa)
		mapa.pisada.connect(audio.marca_actor)
		if mapa.has_signal("acceso"):
			mapa.connect("acceso", acceso)
	limpiar()
	pantalla = "exterior"
	audio.contexto("exterior")
	mapa.activar_exterior(true)
	crear_panel($Interfaz, "Registro de campo", 246)
	encabezado_actor()
	panel.position = Vector2(12, 12)
	caja.add_theme_constant_override("separation", 3)
	for clave in estado.barras:
		var barra := ProgressBar.new()
		barra.show_percentage = false
		barra.value = estado.barras[clave]
		barra.custom_minimum_size.y = 8
		etiqueta("%s   %d / 100" % ["Energía" if clave == "energia" else str(clave).capitalize(), barra.value])
		caja.add_child(barra)
	var destino := estado.siguiente()
	if destino != "":
		etiqueta("Objetivo · " + NOMBRES[destino])
	else:
		boton("Restablecer estación", epilogo)
	var aviso := boton("Radio · %d sin leer" % (recibidos - leidos.size()), radio)
	aviso.icon = preload("res://assets/art_rev_01/muestras/radio.png")
	aviso.add_theme_constant_override("icon_max_width", 28)
	if recibidos > leidos.size():
		aviso.icon = preload("res://assets/art_rev_01/muestras/radio_pendiente.png")
		var pulso := aviso.create_tween().set_loops()
		pulso.tween_property(aviso, "modulate", Color("#efc27a"), 0.9)
		pulso.tween_property(aviso, "modulate", Color.WHITE, 0.9)
	var bolsa := boton("Mochila", ver_mochila)
	bolsa.add_theme_constant_override("icon_max_width", 28)
	bolsa.icon = preload("res://assets/art_rev_01/muestras/inventario_normal.png")
	bolsa.focus_entered.connect(func(): bolsa.icon = preload("res://assets/art_rev_01/muestras/inventario_enfocado.png"))
	bolsa.focus_exited.connect(func(): bolsa.icon = preload("res://assets/art_rev_01/muestras/inventario_normal.png"))
	bolsa.button_down.connect(func(): bolsa.icon = preload("res://assets/art_rev_01/muestras/inventario_activo.png"))
	boton("Menú principal", menu)

func ver_mochila() -> void:
	abrir("mochila", "Mochila de suministros")
	var objetos := mochila.obtener_objetos()
	if objetos.is_empty():
		etiqueta("Recupera suministros en el almacén.")
	var almacen := GridContainer.new()
	almacen.columns = 2
	almacen.add_theme_constant_override("v_separation", 12)
	almacen.add_theme_constant_override("h_separation", 24)
	caja.add_child(almacen)
	for objeto: Dictionary in objetos.values():
		var fila := HBoxContainer.new()
		almacen.add_child(fila)
		var icono := TextureRect.new()
		icono.custom_minimum_size = Vector2(32, 32)
		icono.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		icono.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		icono.texture = objeto.icono
		fila.add_child(icono)
		var nombre := Label.new()
		nombre.text = objeto.nombre
		fila.add_child(nombre)
	
	boton("Volver al exterior", exterior).grab_focus()

func ilustracion(textura: Texture2D, alto: int, padre: Control) -> TextureRect:
	var imagen := TextureRect.new()
	imagen.texture = textura
	imagen.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	imagen.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	imagen.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	imagen.custom_minimum_size = Vector2(alto, alto)
	padre.add_child(imagen)
	return imagen

func encabezado_actor() -> void:
	var fila := HBoxContainer.new()
	caja.add_child(fila)
	ilustracion(RETRATOS.ingeniero, 48, fila)
	var nombre := Label.new()
	nombre.text = "Ingeniero"
	fila.add_child(nombre)

func directorio() -> void:
	abrir("archivo", "Archivo de personajes")
	var lista := GridContainer.new()
	lista.columns = 2
	lista.add_theme_constant_override("h_separation", 18)
	lista.add_theme_constant_override("v_separation", 12)
	caja.add_child(lista)
	for i in VOCES.size():
		var ficha := VBoxContainer.new()
		lista.add_child(ficha)
		ilustracion(RETRATOS[VOCES[i]], 128, ficha)
		var nombre := Label.new()
		nombre.text = CONTACTOS[i]
		ficha.add_child(nombre)
	boton("Volver al menú", menu).grab_focus()

func radio() -> void:
	abrir("radio", "Sintonía   /   Registro del medidor")
	if recibidos == 0:
		etiqueta("A la espera de señal.")
	for i in recibidos:
		var id := "R%02d" % (i+1)
		boton("%s   ·   %s   ·   %s" % [id, transmisiones[id].titulo, "Leído" if i in leidos else "Sin leer"], leer.bind(i))
	boton("Volver al exterior", exterior).grab_focus()

func leer(i: int) -> void:
	if i < 0 or i >= recibidos:
		return
	if i not in leidos:
		leidos.append(i)
	escuchar("R%02d" % (i+1), 0)

func escuchar(id: String, indice: int) -> void:
	var mensaje: Dictionary = transmisiones[id]
	var linea: Dictionary = mensaje.lineas[indice]
	var emisor: Dictionary = biblioteca.emisores[linea.quien]
	abrir("final" if id == "E01" else "mensaje", "Sintonía   /   " + str(mensaje.titulo))
	audio.emisor(linea.quien)
	var fila := HBoxContainer.new()
	fila.add_theme_constant_override("separation", 20)
	caja.add_child(fila)
	ilustracion(preload("res://assets/narrativa/codec/aparato-1.png"), 144, fila)
	if RETRATOS.has(linea.quien):
		var soporte := PanelContainer.new()
		var papel := StyleBoxFlat.new()
		papel.bg_color = Color("#e4d8b8")
		soporte.add_theme_stylebox_override("panel", papel)
		fila.add_child(soporte)
		ilustracion(RETRATOS[linea.quien], 128, soporte)
	var canal := etiqueta("%s     /     %s     ·     %s" % [emisor.nombre_visible, emisor.frecuencia, str(mensaje.tipo).to_upper()])
	canal.theme_type_variation = &"Lectura"
	var dial := DIAL.new()
	dial.custom_minimum_size.y = 24
	dial.frecuencia = str(emisor.frecuencia)
	caja.add_child(dial)
	etiqueta(linea.texto)
	mostrar_gesto("radio")
	if indice + 1 < mensaje.lineas.size():
		boton("Siguiente", escuchar.bind(id, indice+1)).grab_focus()
	if id == "E01":
		var salir := boton("Ver resultado", victoria)
		if indice+1 == mensaje.lineas.size(): salir.grab_focus()
	else:
		boton("Volver al registro", radio).grab_focus()

func acceso(id: String) -> void:
	if pantalla != "exterior" or id not in NOMBRES:
		return
	var fondo := id if id != "almacen" else ""
	abrir("entrada", NOMBRES[id], fondo)
	audio.reproducir_ambiente("contencion" if id == "contencion" else id)
	if id == "almacen":
		ilustracion(preload("res://assets/narrativa/propaganda/p08.png"), 112, caja)
	mostrar_gesto("interaccion")
	if id != estado.siguiente():
		etiqueta("Instalación completada." if id in estado.completados else "Completa primero la instalación anterior.")
	else:
		if id == "contencion":
			var puerta := TextureRect.new()
			var marco := AtlasTexture.new()
			marco.atlas = preload("res://assets/art_prod_01/compuerta_03.png")
			marco.region = Rect2(64, 0, 64, 62)
			puerta.texture = marco
			puerta.custom_minimum_size.y = 96
			puerta.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			puerta.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			caja.add_child(puerta)
		etiqueta("Entrada · −10 agua, −8 comida, −10 energía")
		boton("Iniciar desafío", jugar.bind(id))
	boton("Volver al exterior", exterior)

func jugar(id: String) -> void:
	if pantalla != "entrada" or juego:
		return
	if not estado.entrar(id):
		return
	match id:
		"almacen":
			juego = CARTAS.instantiate()
			juego.limite_intentos = 18
			juego.suministro_recuperado.connect(mochila.guardar_objeto)
		"laboratorio":
			juego = PUZZLE.instantiate()
		"contencion":
			juego = DADOS.instantiate()
			juego.energia_inicial = estado.barras.energia
	juego.visible = true
	limpiar()
	pantalla = "desafio"
	juego.connect("terminado", resultado.bind(id))
	add_child(juego)
	audio.contexto(id)
	for efecto in juego.find_children("*","AudioStreamPlayer",true,false):
		efecto.bus = &"Efectos"
	if id == "contencion":
		juego.get_node("Interfaz/EscenaActores").marca_audio.connect(audio.marca_actor)

func resultado(valor: String, id: String) -> void:
	if pantalla != "desafio" or not juego:
		return
	var premio: StringName = juego.obtener_recompensa() if juego.has_method("obtener_recompensa") else &""
	var gasto: int = juego.obtener_energia_gastada() if id == "contencion" else 0
	if not estado.resolver(valor, premio, gasto):
		return
	var anterior := juego
	juego = null
	if id == "contencion":
		# El estado ya recibió el resultado. Conservamos únicamente la presentación.
		antelacion_visual.call_deferred(anterior)
	else:
		anterior.queue_free()
	if estado.derrota():
		abrir("derrota", "Fin de la expedición")
		mostrar_gesto("derrota")
		etiqueta("Salud agotada. Instalaciones completadas · %d / 3" % estado.completados.size())
		boton("Reiniciar", iniciar)
		return
	abrir("resultado", NOMBRES[id] + " · " + valor.capitalize(), id if id != "almacen" else "")
	if valor == "victoria":
		mostrar_gesto("victoria")
		etiqueta({"almacen": "+25 agua y +20 comida. Ruta al laboratorio abierta.", "laboratorio": "+25 salud. Tarjeta del último búnker recuperada.", "contencion": "+25 energía. Llave de la estación recuperada."}[id])
		var documento := etiqueta(DOCUMENTOS[estado.ORDEN.find(id)])
		documento.hide()
		boton("Leer registro", documento.show, &"documento")
	else:
		if valor == "derrota":
			mostrar_gesto("dano")
		etiqueta("−15 salud." if valor == "derrota" else "Expedición interrumpida.")
	boton("Volver al exterior", exterior)

func epilogo() -> void:
	if not estado.llave:
		return
	escuchar("E01", 0)

func victoria() -> void:
	abrir("victoria", "Victoria · Contacto restablecido")
	mostrar_gesto("victoria")
	etiqueta("Tres instalaciones recuperadas. Salud restante · %d / 100" % estado.barras.salud)
	boton("Reiniciar", iniciar)

func _unhandled_key_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel") and pantalla in ["radio","mensaje","archivo"]:
		get_viewport().set_input_as_handled()
		if pantalla == "archivo":
			menu()
		elif pantalla == "mensaje":
			radio()
		else:
			exterior()

func antelacion_visual(anterior: CanvasLayer) -> void:
	if pantalla not in ["resultado", "derrota"]:
		anterior.queue_free()
		return
	audio.contexto("contencion")
	despedida = anterior
	despedida.layer = $Interfaz.layer + 1
	panel.hide()
	var actores := despedida.get_node("Interfaz/EscenaActores")
	actores.cierre_visual.connect(func():
		if despedida == anterior:
			despedida = null
			audio.contexto(pantalla)
			panel.show()
			var volver := caja.find_children("*", "Button", false, false)
			if not volver.is_empty(): volver.back().grab_focus()
		anterior.queue_free()
	, CONNECT_ONE_SHOT)

func sonido() -> void:
	abrir("sonido", "Sonido y créditos")
	var elegir := OptionButton.new()
	for titulo in ["P1 · Cámara", "P2 · Analógico", "P3 · Síntesis"]:
		elegir.add_item(titulo)
	elegir.select(audio.variante)
	elegir.item_selected.connect(func(i: int):
		audio.variante = i
		audio.contexto("sonido")
	)
	caja.add_child(elegir)
	var muestras := HBoxContainer.new()
	caja.add_child(muestras)
	for direccion in ["a", "b", "c"]:
		boton("Dirección " + direccion.to_upper(), audio.reproducir_musica.bind("dir_" + direccion)).reparent(muestras)
	boton("Escuchar SIA · 88.0", audio.muestra_institucion.bind("sia"))
	boton("Escuchar UTOPIA · 24.0", audio.muestra_institucion.bind("utopia"))
	etiqueta("Audio original de Antigravity. Los tres arreglos del tema son variantes de producción.")
	etiqueta("Cartógrafo A · ART-CHAR-01. Equipo de campo · Astra.")
	boton("Volver al menú", menu).grab_focus()
