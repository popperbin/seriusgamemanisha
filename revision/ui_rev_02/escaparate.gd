extends "res://scripts/flujo.gd"

const Instrumentos := preload("res://revision/ui_rev_02/instrumentos.gd")
@export_enum("exterior", "mochila", "contencion", "radio") var muestra := "exterior"
@export var iconos: Dictionary[StringName, Texture2D] = {}
@export var iconografia_radio: Dictionary[Texture2D, Texture2D] = {}
@export var cuadros_actor: SpriteFrames
var propuesta := true
var instrumental := Instrumentos.tema()

func _ready() -> void:
	super()
	preparar(muestra)

func preparar(destino: String) -> void:
	if is_instance_valid(juego):
		remove_child(juego)
		juego.queue_free()
		juego = null
	iniciar()
	if destino == "contencion":
		estado.completados.assign(["almacen", "laboratorio"])
		estado.tarjeta = true
	elif destino in ["radio", "mochila"]:
		estado.completados.assign(["almacen"])
		for objeto in preload("res://scripts/parejas/tablero.gd").SUMINISTROS:
			mochila.guardar_objeto(objeto.id, objeto.nombre, objeto.imagen)
	exterior()
	match destino:
		"mochila": ver_mochila()
		"radio": radio()
		"contencion":
			acceso("contencion")
			jugar("contencion")

func crear_panel(padre: Node, titulo: String, ancho: int) -> void:
	super(padre, titulo, ancho)
	if propuesta:
		panel.theme = instrumental
		caja.get_child(0).modulate = Color("#f0e6d0")
		caja.add_theme_constant_override("separation", 10)
		caja.get_child(0).add_theme_font_size_override("font_size", 30)

func exterior() -> void:
	super()
	if not propuesta: return
	var mini: Control = mapa.get_node("Minimapa")
	mini.pivot_offset = Vector2(0, mini.size.y)
	mini.scale = Vector2(1.55, 1.55)
	caja.custom_minimum_size.x = 320
	# Agrupar lectura y escala en una sola fila para liberar superficie de mapa.
	for barra in caja.get_children():
		if barra is ProgressBar:
			var nombre := caja.get_child(barra.get_index()-1) as Label
			var fila := HBoxContainer.new()
			caja.add_child(fila)
			caja.move_child(fila, nombre.get_index())
			nombre.reparent(fila)
			nombre.custom_minimum_size.x = 145
			barra.reparent(fila)
			Instrumentos.configurar_medidor(barra)
			barra.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			barra.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	panel.minimum_size_changed.connect(panel.reset_size, CONNECT_DEFERRED)
	panel.reset_size.call_deferred()
	for control in caja.get_children():
		if control is Button:
			control.grab_focus()
			break

func ver_mochila() -> void:
	if not propuesta:
		super()
		return
	abrir("mochila", "Mochila de suministros")
	var objetos := mochila.obtener_objetos()
	caja.add_child(Instrumentos.lectura("SUMINISTROS REGISTRADOS   %02d" % objetos.size()))
	var detalle := etiqueta("Selecciona un suministro para consultarlo." if objetos.size() else "Recupera suministros en el almacén.")
	var grilla := GridContainer.new()
	grilla.columns = 2
	grilla.add_theme_constant_override("h_separation", 8)
	grilla.add_theme_constant_override("v_separation", 8)
	caja.add_child(grilla)
	for id in objetos:
		var objeto: Dictionary = objetos[id]
		var ficha := Instrumentos.ranura(objeto.nombre, iconos.get(id, objeto.icono))
		grilla.add_child(ficha)
		ficha.pressed.connect(func(): detalle.text = "Suministro recuperado · " + ficha.text)
	etiqueta("Iconos de Game-icons.net · Delapouite, Lorc y rihlsul · CC BY 3.0 · Adaptados a PNG").theme_type_variation = &"Lectura"
	var volver := boton("Volver al exterior", exterior)
	(grilla.get_child(0) if grilla.get_child_count() else volver).grab_focus()

func radio() -> void:
	super()
	if propuesta and recibidos > 0:
		var aviso := Instrumentos.lectura("%02d RECIBIDAS    %02d SIN LEER" % [recibidos, recibidos-leidos.size()])
		caja.add_child(aviso)
		caja.move_child(aviso, 1)
		caja.get_child(2).grab_focus()

func jugar(id: String) -> void:
	super(id)
	if propuesta and id == "contencion" and is_instance_valid(juego):
		var consola: Control = juego.get_node("Interfaz")
		consola.theme = instrumental
		for lado in ["Jugador", "Enemigo"]:
			var marco: PanelContainer = consola.get_node("Margen/Contenido/Contrincantes/"+lado)
			marco.add_theme_stylebox_override("panel", Instrumentos.placa(Color("#252a25"), Instrumentos.SERVICIO if lado == "Jugador" else Instrumentos.ARENA, 10))
		var reglas: Label = consola.get_node("Margen/Contenido/Reglas")
		reglas.add_theme_font_size_override("font_size", 22)
		reglas.add_theme_color_override("font_color", Color("#fff1d5"))
		var orden := [juego.get_node("%TiradaNormal"), juego.get_node("%TiradaImpulsada"), juego.get_node("%Salir")]
		for i in orden.size():
			orden[i].focus_next = orden[i].get_path_to(orden[(i+1)%orden.size()])
			orden[i].focus_previous = orden[i].get_path_to(orden[i-1])
		orden[0].grab_focus()

func _unhandled_key_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		var destinos := [KEY_F1, KEY_F2, KEY_F3, KEY_F4]
		if event.keycode in destinos:
			preparar(["exterior", "mochila", "contencion", "radio"][destinos.find(event.keycode)])
			get_viewport().set_input_as_handled()
			return
		if propuesta and pantalla == "mochila" and event.is_action_pressed("ui_cancel"):
			exterior()
			get_viewport().set_input_as_handled()
			return
	super(event)

func menu() -> void:
	super()
	if propuesta:
		var jugar_boton := get_viewport().gui_get_focus_owner() as Button
		if jugar_boton:
			jugar_boton.custom_minimum_size.y = 54
			jugar_boton.add_theme_font_size_override("font_size", 30)
			jugar_boton.add_theme_stylebox_override("normal", Instrumentos.placa(Color("#41583e"), Instrumentos.SERVICIO, 8))

func ilustracion(textura: Texture2D, alto: int, padre: Control) -> TextureRect:
	if propuesta and pantalla in ["menu","mensaje","final"]:
		var marco := PanelContainer.new()
		padre.add_child(marco)
		marco.add_theme_stylebox_override("panel", Instrumentos.placa(Color("#384238"), Instrumentos.ARENA, 4))
		return super(iconografia_radio.get(textura, textura), alto, marco)
	return super(textura, alto, padre)

func mostrar_gesto(accion: StringName) -> void:
	super(accion)
	if propuesta:
		var espacio := caja.get_child(-1) as Control
		var actor := espacio.get_child(0) as AnimatedSprite2D
		if cuadros_actor and cuadros_actor.has_animation(accion):
			actor.sprite_frames = cuadros_actor
			actor.play(accion)
		espacio.custom_minimum_size.y = 160
		actor.scale = Vector2(4,4)
		actor.position = Vector2(48,160)

func escuchar(id: String, indice: int) -> void:
	super(id, indice)
	if propuesta:
		for control in caja.get_children():
			if control is Label and control.theme_type_variation == &"Lectura":
				control.text = control.text.replace("AUTOMATICO","AUTOMÁTICO").replace("CONVERSACION","CONVERSACIÓN")
			if control is Button and control.text == "Ver resultado":
				control.flat = true

func abrir(id: String, titulo: String, fondo := "") -> void:
	super(id, titulo, fondo)
	if propuesta and id in ["victoria","derrota"]:
		var victoria_lograda := id == "victoria"
		panel.add_theme_stylebox_override("panel", Instrumentos.placa(Color("#24382b") if victoria_lograda else Color("#412c2a"), Instrumentos.SERVICIO if victoria_lograda else Color("#ff937f"), 18))

func boton(texto: String, accion: Callable, sonido_ui := &"confirmar") -> Button:
	var control := super(texto, accion, sonido_ui)
	if propuesta and pantalla in ["victoria","derrota"] and texto == "Reiniciar":
		control.grab_focus()
	return control
