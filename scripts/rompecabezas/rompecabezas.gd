extends CanvasLayer

signal terminado(resultado: String)

const SONIDO_DESLIZAR := preload("res://assets/audio/interfaz/cambio.ogg")
const SONIDO_CREDENCIAL := preload("res://assets/audio/juego/acierto.ogg")
const TARJETA_BUNKER_FINAL := &"tarjeta_bunker_final"
const COLUMNAS := 3
const FILAS := 2
const TOTAL_CASILLAS := COLUMNAS * FILAS
const CASILLA_VACIA := TOTAL_CASILLAS - 1
const MOVIMIENTOS_MEZCLA := 25
const COLOR_SECUNDARIO := Color("#adb4a1")
const COLOR_AMBAR := Color("#efc27a")
const COLOR_ACIERTO := Color("#c5d9a2")

@export var imagen_credencial: Texture2D

@onready var _interfaz: Control = %Interfaz
@onready var _particulas: CPUParticles2D = %ParticulasLaboratorio
@onready var _tablero: GridContainer = %Piezas
@onready var _referencia: TextureRect = %ImagenReferencia
@onready var _credencial_armada: TextureRect = %CredencialArmada
@onready var _luz_credencial: TextureRect = %LuzCredencial
@onready var _material_luz := _luz_credencial.material as ShaderMaterial
@onready var _sonido: AudioStreamPlayer = %SonidoRompecabezas
@onready var _indicacion: Label = %IndicacionPuzzle
@onready var _contador: Label = %ContadorMovimientos
@onready var _estado_acceso: Label = %EstadoAcceso
@onready var _mensaje_acceso: Label = %MensajeAcceso
@onready var _reiniciar: Button = %ReiniciarPuzzle
@onready var _salir: Button = %SalirPuzzle

var _casillas: Array[Button] = []
var _recortes: Array[AtlasTexture] = []
var _orden: Array[int] = []
var _posicion_vacia := CASILLA_VACIA
var _movimientos := 0
var _resultado := ""
var _barrido: Tween


func _ready() -> void:
	if process_mode == Node.PROCESS_MODE_DISABLED:
		return

	get_viewport().size_changed.connect(_ajustar_interfaz)
	_ajustar_interfaz()
	_casillas.assign(_tablero.get_children())
	assert(imagen_credencial != null, "Asigna una imagen de la credencial en el Inspector.")
	assert(_casillas.size() == TOTAL_CASILLAS, "La cuadrícula debe tener seis casillas.")
	_referencia.texture = imagen_credencial
	_credencial_armada.texture = imagen_credencial
	_luz_credencial.texture = imagen_credencial
	_preparar_piezas()
	_iniciar_partida()
	MusicaFondo.reproducir(MusicaFondo.Pista.BUNQUER)
	_configurar_prueba_local.call_deferred()


func configurar_prueba_local(activa: bool) -> void:
	_reiniciar.visible = activa


func obtener_boton_salida() -> Button:
	return _salir


func obtener_recompensa() -> StringName:
	return TARJETA_BUNKER_FINAL if _resultado == "victoria" else &""


func _configurar_prueba_local() -> void:
	configurar_prueba_local(get_tree().current_scene == self)


func _ajustar_interfaz() -> void:
	_interfaz.size = get_viewport().get_visible_rect().size
	_particulas.position = _interfaz.size * 0.5
	_particulas.emission_rect_extents = _particulas.position + Vector2(80, 45)


func _preparar_piezas() -> void:
	for indice in TOTAL_CASILLAS:
		_casillas[indice].pressed.connect(_deslizar.bind(indice))

	var medida := imagen_credencial.get_size() / Vector2(COLUMNAS, FILAS)
	for indice in CASILLA_VACIA:
		var columna := indice % COLUMNAS
		var fila := 0 if indice < COLUMNAS else 1
		var recorte := AtlasTexture.new()
		recorte.atlas = imagen_credencial
		recorte.region = Rect2(Vector2(columna, fila) * medida, medida)
		recorte.filter_clip = true
		_recortes.append(recorte)


func _iniciar_partida() -> void:
	_sonido.stop()
	if _barrido and _barrido.is_running():
		_barrido.kill()
	_luz_credencial.hide()
	_mezclar_tablero()
	_movimientos = 0
	_resultado = ""

	_tablero.show()
	_credencial_armada.hide()
	_estado_acceso.text = "ACCESO PENDIENTE"
	_estado_acceso.add_theme_color_override(&"font_color", COLOR_AMBAR)
	_mensaje_acceso.text = "Reconstruye la tarjeta para usarla en el lector del último búnker."
	_estado("Elige una pieza junto a la casilla vacía.", COLOR_SECUNDARIO)
	_salir.disabled = false
	_reiniciar.text = "Reiniciar"
	_actualizar_tablero()


func _mezclar_tablero() -> void:
	_orden.assign(range(TOTAL_CASILLAS))
	_posicion_vacia = CASILLA_VACIA
	var posicion_anterior := -1
	# Partimos del tablero resuelto y lo mezclamos con movimientos legales.
	for _movimiento in MOVIMIENTOS_MEZCLA:
		var opciones: Array[int] = []
		for indice in TOTAL_CASILLAS:
			if indice != posicion_anterior and _es_adyacente(indice):
				opciones.append(indice)
		posicion_anterior = _posicion_vacia
		_mover_pieza(opciones.pick_random())

	if _esta_resuelto():
		_mover_pieza(CASILLA_VACIA - 1)


func _deslizar(indice: int) -> void:
	if not _resultado.is_empty() or not _es_adyacente(indice):
		return

	var recuperar_foco := _casillas[indice].has_focus()
	var destino := _posicion_vacia
	_mover_pieza(indice)
	_movimientos += 1
	_actualizar_tablero()
	if _esta_resuelto():
		_finalizar("victoria")
		return
	_reproducir_sonido(SONIDO_DESLIZAR)
	if recuperar_foco:
		_casillas[destino].grab_focus()


func _es_adyacente(indice: int) -> bool:
	var distancia := absi(indice - _posicion_vacia)
	var distancia_columnas := absi(indice % COLUMNAS - _posicion_vacia % COLUMNAS)
	return distancia == COLUMNAS or (distancia == 1 and distancia_columnas == 1)


func _mover_pieza(indice: int) -> void:
	_orden[_posicion_vacia] = _orden[indice]
	_orden[indice] = CASILLA_VACIA
	_posicion_vacia = indice


func _esta_resuelto() -> bool:
	for indice in TOTAL_CASILLAS:
		if _orden[indice] != indice:
			return false
	return true


func _actualizar_tablero() -> void:
	_contador.text = str(_movimientos)
	for indice in TOTAL_CASILLAS:
		var boton := _casillas[indice]
		var fragmento := boton.get_node("Fragmento") as TextureRect
		var es_vacia := indice == _posicion_vacia
		fragmento.texture = null if es_vacia else _recortes[_orden[indice]]
		boton.flat = es_vacia
		boton.disabled = not _es_adyacente(indice)
		boton.accessibility_name = "Casilla vacía" if es_vacia else "Fragmento %d en posición %d" % [_orden[indice] + 1, indice + 1]


func _finalizar(resultado: String) -> void:
	if not _resultado.is_empty():
		return

	_resultado = resultado
	_salir.disabled = true
	_reiniciar.text = "Volver a jugar"
	for casilla in _casillas:
		casilla.disabled = true

	if resultado == "victoria":
		_tablero.hide()
		_credencial_armada.show()
		_material_luz.set_shader_parameter(&"avance", 0.0)
		_luz_credencial.show()
		_barrido = create_tween()
		_barrido.tween_property(_material_luz, "shader_parameter/avance", 1.0, 0.8)
		_barrido.tween_callback(_luz_credencial.hide)
		_reproducir_sonido(SONIDO_CREDENCIAL)
		_estado("Credencial reconstruida.", COLOR_ACIERTO)
		_estado_acceso.text = "TARJETA RECUPERADA"
		_estado_acceso.add_theme_color_override(&"font_color", COLOR_ACIERTO)
		_mensaje_acceso.text = "La tarjeta está lista para el lector del último búnker."
	else:
		_sonido.stop()
		_estado("Abandonaste el rompecabezas.", COLOR_SECUNDARIO)

	if _reiniciar.visible:
		_reiniciar.grab_focus()
	terminado.emit(resultado)


func _reproducir_sonido(sonido: AudioStream) -> void:
	_sonido.stream = sonido
	_sonido.play()


func _estado(mensaje: String, color: Color) -> void:
	_indicacion.text = mensaje
	_indicacion.add_theme_color_override(&"font_color", color)
