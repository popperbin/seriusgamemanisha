extends Node

const CARTOGRAFO := preload("res://assets/art_char_01/cartografo/cartografo.tscn")
const CARTAS := preload("res://scenes/levels/almacen/cartas.tscn")
const PUZZLE := preload("res://scenes/levels/rompecabezas/rompecabezas.tscn")
const DADOS := preload("res://scenes/levels/contencion/dados.tscn")
const Mochila := preload("res://scripts/mochila.gd")
var mochila: Mochila
const MAPA := "res://scenes/core/mapa_completo.tscn"
const RADIO := ["SIA · Su solicitud de alimentos ha sido aprobada. La entrega se realizará cuando se restablezca el servicio de entregas.", "Señal desconocida · ¿Estación central? Si alguien sigue ahí… no esperen otra autorización. [Interferencia].", "Módulo local · La seguridad de los ocupantes constituye nuestra prioridad. Para abandonar la instalación, solicite permiso en la terminal de salida."]
const DOCUMENTOS := ["Registro de distribución 014 · La evacuación oficial ha concluido. SIA solicita mantener el abastecimiento de las instalaciones subterráneas. Número de ocupantes: pendiente de validación.", "Informe 028 · Las estaciones continúan operativas. La comunicación entre regiones fue deshabilitada mediante una orden de aislamiento. Autor de la orden: acceso restringido.", "Protocolo de continuidad biológica · Los organismos han desarrollado una capacidad de adaptación no prevista. Se suspende el traslado a instalaciones civiles. Solicitud de revisión: en espera."]
const NOMBRES := {"almacen": "Almacén", "laboratorio": "Laboratorio", "contencion": "Contención"}
const EstadoPartida := preload("res://scripts/estado.gd")
@onready var estado: EstadoPartida = get_node("/root/Estado")
var mapa: Node2D
var juego: Node
var panel: PanelContainer
var caja: VBoxContainer
var leidos: Array[int] = []
var recibidos := 0
var pantalla := ""

func _ready() -> void:
	menu()

func limpiar() -> void:
	for nodo in $Interfaz.get_children():
		$Interfaz.remove_child(nodo)
		nodo.queue_free()
	if mapa:
		mapa.activar_exterior(false)

func abrir(id: String, titulo: String, fondo := "") -> void:
	limpiar()
	pantalla = id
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
	var estilo := StyleBoxFlat.new()
	estilo.bg_color = Color("#1d302feb")
	for lado in [SIDE_LEFT, SIDE_TOP, SIDE_RIGHT, SIDE_BOTTOM]:
		estilo.set_content_margin(lado, 16)
	panel.add_theme_stylebox_override("panel", estilo)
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

func boton(texto: String, accion: Callable) -> Button:
	var b := Button.new()
	b.text = texto
	caja.add_child(b)
	b.pressed.connect(accion)
	return b

func menu() -> void:
	if mapa:
		mapa.queue_free()
		mapa = null
	abrir("menu", "MATNICHAN · Última señal")
	boton("Jugar", iniciar).grab_focus()
	boton("Cómo jugar", ayuda)
	boton("Salir", get_tree().quit)
	etiqueta("Versión " + str(ProjectSettings.get_setting("application/config/version"))).modulate.a = 0.6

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
		if mapa.has_signal("acceso"):
			mapa.connect("acceso", acceso)
	limpiar()
	pantalla = "exterior"
	mapa.activar_exterior(true)
	crear_panel($Interfaz, "Registro de campo", 246)
	panel.position = Vector2(12, 12)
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
	aviso.icon = preload("res://assets/parejas/radio.png")
	aviso.add_theme_constant_override("icon_max_width", 28)
	if recibidos > leidos.size():
		var pulso := aviso.create_tween().set_loops()
		pulso.tween_property(aviso, "modulate", Color("#efc27a"), 0.9)
		pulso.tween_property(aviso, "modulate", Color.WHITE, 0.9)
	boton("Mochila", ver_mochila)
	boton("Menú principal", menu)

func ver_mochila() -> void:
	abrir("mochila", "Mochila de suministros")
	var objetos := mochila.obtener_objetos()
	if objetos.is_empty():
		etiqueta("Recupera suministros en el almacén.")
	for objeto: Dictionary in objetos.values():
		var fila := HBoxContainer.new()
		caja.add_child(fila)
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

func radio() -> void:
	abrir("radio", "Registro de radio")
	mostrar_gesto("radio")
	if recibidos == 0:
		etiqueta("A la espera de señal.")
	for i in recibidos:
		boton("R0%d · %s" % [i+1, RADIO[i].get_slice(" · ", 0)], leer.bind(i))
	boton("Volver al exterior", exterior)

func leer(i: int) -> void:
	if i not in leidos:
		leidos.append(i)
	abrir("mensaje", "R0%d" % (i+1))
	mostrar_gesto("radio")
	etiqueta(RADIO[i])
	boton("Cerrar mensaje", radio)

func acceso(id: String) -> void:
	if pantalla != "exterior" or id not in NOMBRES:
		return
	var fondo := id if id != "almacen" else ""
	abrir("entrada", NOMBRES[id], fondo)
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

func resultado(valor: String, id: String) -> void:
	if pantalla != "desafio" or not juego:
		return
	var premio: StringName = juego.obtener_recompensa() if juego.has_method("obtener_recompensa") else &""
	var gasto: int = juego.obtener_energia_gastada() if id == "contencion" else 0
	if not estado.resolver(valor, premio, gasto):
		return
	juego.queue_free()
	juego = null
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
		boton("Leer registro", documento.show)
	else:
		if valor == "derrota":
			mostrar_gesto("dano")
		etiqueta("−15 salud." if valor == "derrota" else "Expedición interrumpida.")
	boton("Volver al exterior", exterior)

func epilogo() -> void:
	if not estado.llave:
		return
	abrir("final", "Estación restablecida")
	etiqueta("[Ingeniero] Era una grabación. Lleva años repitiéndose.\n\n[Ingeniero] Aquí estación central SIA. Si alguien puede escucharme… responda.\n\n[Estática]\n\n[Refugio 07] Aquí refugio 07. Te escuchamos.")
	boton("Omitir y ver resultado", victoria)

func victoria() -> void:
	abrir("victoria", "Victoria · Contacto restablecido")
	mostrar_gesto("victoria")
	etiqueta("Tres instalaciones recuperadas. Salud restante · %d / 100" % estado.barras.salud)
	boton("Reiniciar", iniciar)
