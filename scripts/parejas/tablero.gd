extends CanvasLayer

signal terminado(resultado: String)
signal suministro_recuperado(id: StringName, nombre: String, icono: Texture2D)

const Carta := preload("res://scripts/parejas/carta.gd")
const BOTIQUIN := &"botiquin"
const SONIDO_ERROR := preload("res://assets/audio/juego/error.ogg")
const SONIDO_ACIERTO := preload("res://assets/audio/juego/acierto.ogg")
const SONIDO_VICTORIA := preload("res://assets/audio/juego/victoria_cartas.ogg")
const COLOR_SECUNDARIO := Color("#adb4a1")
const COLOR_AMBAR := Color("#efc27a")
const COLOR_ACIERTO := Color("#c5d9a2")
const COLOR_ERROR := Color("#f5a594")

const SUMINISTROS := [
	{
		"id": BOTIQUIN,
		"nombre": "Botiquín",
		"imagen": preload("res://assets/parejas/botiquin.png"),
		"color": Color("#f0aa91"),
		"dato": "Guarda un botiquín de primeros auxilios con tus suministros de emergencia.",
	},
	{
		"id": &"agua",
		"nombre": "Botella de agua",
		"imagen": preload("res://assets/parejas/agua.png"),
		"color": Color("#8cd6eb"),
		"dato": "Reserva agua embotellada y sellada para beber durante una emergencia radiológica.",
	},
	{
		"id": &"barras",
		"nombre": "Barras de energía",
		"imagen": preload("res://assets/parejas/barras.png"),
		"color": Color("#efc27a"),
		"dato": "Elige alimentos que puedas comer sin cocinarlos y conserva sus envoltorios cerrados.",
	},
	{
		"id": &"racion",
		"nombre": "Kit de alimento militar",
		"imagen": preload("res://assets/parejas/racion.png"),
		"color": Color("#c0d39a"),
		"dato": "Guarda raciones y otros alimentos en envases bien cerrados.",
	},
	{
		"id": &"inyeccion",
		"nombre": "Inyección",
		"imagen": preload("res://assets/parejas/inyeccion.png"),
		"color": Color("#c9b8eb"),
		"dato": "Si tienes un medicamento inyectable recetado, consérvalo según las indicaciones del personal de salud.",
	},
	{
		"id": &"radio",
		"nombre": "Radio de emergencia",
		"imagen": preload("res://assets/parejas/radio.png"),
		"color": Color("#a1bf82"),
		"dato": "Una radio de pilas permite seguir los avisos de las autoridades durante una emergencia radiológica.",
	},
]

## Plantilla de la carta que se instancia en cada posición del tablero.
@export var escena_carta: PackedScene

## Cero permite jugar sin límite. El mapa puede fijar el límite antes de abrir el desafío.
@export_range(0, 99) var limite_intentos := 0

@onready var _tablero: Node2D = %Tablero
@onready var _posiciones: Node2D = %Posiciones
@onready var _contenedor_cartas: Node2D = %Cartas
@onready var _interfaz: Control = %Interfaz
@onready var _particulas_ambientales: Array[CPUParticles2D] = [%CenizaAmbiental, %MotasRadiactivas]
@onready var _espacio_cartas: Control = %EspacioCartas
@onready var _inventario: VBoxContainer = %Inventario
@onready var _estado_inventario: Label = %EstadoInventario
@onready var _contador_parejas: Label = %ContadorParejas
@onready var _contador_intentos: Label = %ContadorIntentos
@onready var _indicacion: Label = %Indicacion
@onready var _encabezado_dato: Label = %EncabezadoDato
@onready var _dato: Label = %Dato
@onready var _reiniciar: Button = %Reiniciar
@onready var _salir: Button = %Salir
@onready var _espera: Timer = %Espera
@onready var _sonido_cartas: AudioStreamPlayer = %SonidoCartas
@onready var _volumen_base_db := _sonido_cartas.volume_db

var _cartas: Array[Carta] = []
var _abiertas: Array[Carta] = []
var _parejas := 0
var _intentos := 0
var _resultado := ""


func _ready() -> void:
	if process_mode == Node.PROCESS_MODE_DISABLED:
		return

	get_viewport().physics_object_picking = true
	get_viewport().size_changed.connect(_ajustar_interfaz)
	_espacio_cartas.item_rect_changed.connect(_ubicar_cartas, CONNECT_DEFERRED)
	_ajustar_interfaz()
	_crear_cartas()
	_iniciar_partida()
	MusicaFondo.reproducir(MusicaFondo.Pista.BUNQUER)
	_distinguir_prueba_local.call_deferred()


func configurar_prueba_local(activa: bool) -> void:
	_reiniciar.visible = activa


func obtener_boton_salida() -> Button:
	return _salir


func _crear_cartas() -> void:
	assert(escena_carta != null, "Asigna carta.tscn en el inspector de Capa Cartas.")
	assert(_posiciones.get_child_count() == SUMINISTROS.size() * 2, "Debe haber dos posiciones por suministro.")

	for posicion: Marker2D in _posiciones.get_children():
		var carta := escena_carta.instantiate() as Carta
		carta.name = "Carta%02d" % (posicion.get_index() + 1)
		carta.position = posicion.position
		carta.seleccionada.connect(_elegir)
		_contenedor_cartas.add_child(carta)
		_cartas.append(carta)


func _distinguir_prueba_local() -> void:
	configurar_prueba_local(get_tree().current_scene == self)


func _ajustar_interfaz() -> void:
	_interfaz.size = get_viewport().get_visible_rect().size
	var centro := _interfaz.size * 0.5
	for emisor in _particulas_ambientales:
		emisor.position = centro
		emisor.emission_rect_extents = centro + Vector2(80, 45)
	_ubicar_cartas.call_deferred()


func _ubicar_cartas() -> void:
	_tablero.global_position = _espacio_cartas.global_position


func _iniciar_partida() -> void:
	_espera.stop()
	_sonido_cartas.stop()
	_abiertas.clear()
	_parejas = 0
	_intentos = 0
	_resultado = ""

	# Reutilizamos las cartas y barajamos sus suministros al reiniciar.
	var mazo: Array[int] = []
	for indice in SUMINISTROS.size():
		mazo.append(indice)
		mazo.append(indice)
		_actualizar_inventario(indice, false)
	mazo.shuffle()

	for posicion in mazo.size():
		var indice := mazo[posicion]
		var suministro: Dictionary = SUMINISTROS[indice]
		_cartas[posicion].preparar(indice, suministro["nombre"], suministro["imagen"], suministro["color"])

	_contadores()
	_reiniciar.text = "Reiniciar"
	_salir.disabled = false
	_estado_inventario.text = "Objetos del refugio"
	_estado("Elige una carta para empezar.", COLOR_SECUNDARIO)
	_encabezado_dato.text = "CUADERNO DEL REFUGIO"
	_dato.text = "En una emergencia radiológica, entra en un edificio, permanece adentro y sigue los avisos oficiales."


func _elegir(carta: Carta) -> void:
	if not _resultado.is_empty() or _abiertas.size() == 2 or carta.estado != Carta.Estado.OCULTA:
		return

	carta.mostrar(Carta.Estado.ABIERTA)
	_abiertas.append(carta)
	if _abiertas.size() == 1:
		_estado("Busca la carta que coincida.", COLOR_AMBAR)
		return

	_intentos += 1
	var primera := _abiertas[0]
	if primera.suministro != carta.suministro:
		_contadores()
		primera.mostrar(Carta.Estado.DISTINTA)
		carta.mostrar(Carta.Estado.DISTINTA)
		_estado("No coinciden. Recuerda sus posiciones.", COLOR_ERROR)
		_reproducir_sonido(SONIDO_ERROR, 7.0)
		_espera.start()
		return

	var recuperar_foco := primera.foco_teclado.has_focus() or carta.foco_teclado.has_focus()
	primera.mostrar(Carta.Estado.RECUPERADA)
	carta.mostrar(Carta.Estado.RECUPERADA)
	_abiertas.clear()
	_parejas += 1
	_contadores()
	_actualizar_inventario(carta.suministro, true)
	var suministro: Dictionary = SUMINISTROS[carta.suministro]
	_encabezado_dato.text = "CUADERNO · " + String(suministro["nombre"]).to_upper()
	_dato.text = suministro["dato"]
	suministro_recuperado.emit(suministro["id"], suministro["nombre"], suministro["imagen"])

	if _parejas == SUMINISTROS.size():
		_finalizar("victoria")
		return
	_reproducir_sonido(SONIDO_ACIERTO)
	if _agoto_intentos():
		_finalizar("derrota")
		return

	_estado("Pareja recuperada. Elige otra carta.", COLOR_ACIERTO)
	if recuperar_foco:
		for disponible in _cartas:
			if disponible.estado == Carta.Estado.OCULTA:
				disponible.foco_teclado.grab_focus()
				break


func _cerrar_distintas() -> void:
	for carta in _abiertas:
		carta.mostrar(Carta.Estado.OCULTA)
	_abiertas.clear()
	if _agoto_intentos():
		_finalizar("derrota")
	else:
		_estado("Elige dos cartas para volver a intentar.", COLOR_SECUNDARIO)


func _agoto_intentos() -> bool:
	return limite_intentos > 0 and _intentos >= limite_intentos


func _finalizar(resultado: String) -> void:
	if not _resultado.is_empty():
		return

	_resultado = resultado
	_espera.stop()
	for carta in _abiertas:
		carta.mostrar(Carta.Estado.OCULTA)
	_abiertas.clear()
	for carta in _cartas:
		carta.habilitar_seleccion(false)

	match resultado:
		"victoria":
			_estado("¡Almacén completo! Recuperaste agua, comida y el registro.", COLOR_ACIERTO)
			_estado_inventario.text = "Todos los objetos recuperados"
			_reproducir_sonido(SONIDO_VICTORIA, 7.0)
		"derrota":
			_estado("Agotaste los intentos del almacén.", COLOR_ERROR)
		"abandono":
			_estado("Saliste del almacén.", COLOR_SECUNDARIO)
			_sonido_cartas.stop()

	_salir.disabled = true
	_reiniciar.text = "Volver a jugar"
	if _reiniciar.visible:
		_reiniciar.grab_focus()
	terminado.emit(resultado)


func _reproducir_sonido(sonido: AudioStream, ganancia_db: float = 0.0) -> void:
	_sonido_cartas.stream = sonido
	_sonido_cartas.volume_db = _volumen_base_db + ganancia_db
	_sonido_cartas.play()


func _actualizar_inventario(indice: int, recuperado: bool) -> void:
	var fila := _inventario.get_child(indice)
	var marca := fila.get_node("Marca") as Label
	var icono := fila.get_node("Icono") as TextureRect
	marca.text = "✓" if recuperado else "○"
	marca.accessibility_name = "Recuperado" if recuperado else "Pendiente"
	marca.add_theme_color_override(&"font_color", COLOR_ACIERTO if recuperado else COLOR_SECUNDARIO)
	var tinta: Color = SUMINISTROS[indice]["color"]
	icono.self_modulate = tinta if recuperado else Color("#a6ad97")


func _contadores() -> void:
	_contador_parejas.text = "%d / %d" % [_parejas, SUMINISTROS.size()]
	_contador_intentos.text = str(_intentos)
	if limite_intentos > 0:
		_contador_intentos.text += " / %d" % limite_intentos


func _estado(mensaje: String, color: Color) -> void:
	_indicacion.text = mensaje
	_indicacion.add_theme_color_override(&"font_color", color)
