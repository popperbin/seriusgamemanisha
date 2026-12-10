extends CanvasLayer

signal terminado(resultado: String)

const TARJETA_BUNKER_FINAL := &"tarjeta_bunker_final"
const COLUMNAS := 3
const FILAS := 2
const TOTAL_PIEZAS := COLUMNAS * FILAS
const COLOR_SECUNDARIO := Color("#adb4a1")
const COLOR_AMBAR := Color("#efc27a")
const COLOR_ACIERTO := Color("#c5d9a2")

@export var imagen_credencial: Texture2D

@onready var _interfaz: Control = %Interfaz
@onready var _tablero: GridContainer = %Piezas
@onready var _referencia: TextureRect = %ImagenReferencia
@onready var _credencial_armada: TextureRect = %CredencialArmada
@onready var _indicacion: Label = %IndicacionPuzzle
@onready var _contador: Label = %ContadorMovimientos
@onready var _estado_acceso: Label = %EstadoAcceso
@onready var _mensaje_acceso: Label = %MensajeAcceso
@onready var _reiniciar: Button = %ReiniciarPuzzle
@onready var _salir: Button = %SalirPuzzle

var _piezas: Array[Button] = []
var _recortes: Array[AtlasTexture] = []
var _orden: Array[int] = []
var _seleccion := -1
var _movimientos := 0
var _resultado := ""


func _ready() -> void:
	if process_mode == Node.PROCESS_MODE_DISABLED:
		return

	get_viewport().size_changed.connect(_ajustar_interfaz)
	_ajustar_interfaz()
	_piezas.assign(_tablero.get_children())
	assert(imagen_credencial != null, "Asigna una imagen de la credencial en el Inspector.")
	assert(_piezas.size() == TOTAL_PIEZAS, "La cuadrícula debe tener seis piezas.")
	_referencia.texture = imagen_credencial
	_credencial_armada.texture = imagen_credencial
	_preparar_piezas()
	_iniciar_partida()
	_configurar_prueba_local.call_deferred()


func configurar_prueba_local(activa: bool) -> void:
	_reiniciar.visible = activa


func obtener_recompensa() -> StringName:
	return TARJETA_BUNKER_FINAL if _resultado == "victoria" else &""


func _configurar_prueba_local() -> void:
	configurar_prueba_local(get_tree().current_scene == self)


func _ajustar_interfaz() -> void:
	_interfaz.size = get_viewport().get_visible_rect().size


func _preparar_piezas() -> void:
	var medida := imagen_credencial.get_size() / Vector2(COLUMNAS, FILAS)
	for indice in TOTAL_PIEZAS:
		var columna := indice % COLUMNAS
		var fila := 0 if indice < COLUMNAS else 1
		var recorte := AtlasTexture.new()
		recorte.atlas = imagen_credencial
		recorte.region = Rect2(Vector2(columna, fila) * medida, medida)
		recorte.filter_clip = true
		_recortes.append(recorte)
		_piezas[indice].pressed.connect(_elegir.bind(indice))


func _iniciar_partida() -> void:
	_orden.assign(range(TOTAL_PIEZAS))
	_orden.shuffle()
	if _esta_resuelto():
		_intercambiar(0, 1)
	_seleccion = -1
	_movimientos = 0
	_resultado = ""

	_tablero.show()
	_credencial_armada.hide()
	_estado_acceso.text = "ACCESO PENDIENTE"
	_estado_acceso.add_theme_color_override(&"font_color", COLOR_AMBAR)
	_mensaje_acceso.text = "Reconstruye la tarjeta para usarla en el lector del último búnker."
	_estado("Selecciona una pieza.", COLOR_SECUNDARIO)
	_salir.disabled = false
	_reiniciar.text = "Reiniciar"
	_actualizar_tablero()


func _elegir(indice: int) -> void:
	if not _resultado.is_empty():
		return

	if indice == _seleccion:
		_seleccion = -1
		_estado("Selecciona una pieza.", COLOR_SECUNDARIO)
	elif _seleccion == -1:
		_seleccion = indice
		_estado("Selecciona otra pieza para intercambiarlas.", COLOR_AMBAR)
	else:
		_intercambiar(_seleccion, indice)
		_seleccion = -1
		_movimientos += 1
		_estado("Piezas intercambiadas. Elige la siguiente.", COLOR_SECUNDARIO)

	_actualizar_tablero()
	if _esta_resuelto():
		_finalizar("victoria")


func _intercambiar(primera: int, segunda: int) -> void:
	var recorte := _orden[primera]
	_orden[primera] = _orden[segunda]
	_orden[segunda] = recorte


func _esta_resuelto() -> bool:
	for indice in TOTAL_PIEZAS:
		if _orden[indice] != indice:
			return false
	return true


func _actualizar_tablero() -> void:
	_contador.text = str(_movimientos)
	for indice in TOTAL_PIEZAS:
		var boton := _piezas[indice]
		var fragmento := boton.get_node("Fragmento") as TextureRect
		fragmento.texture = _recortes[_orden[indice]]
		boton.disabled = false
		boton.set_pressed_no_signal(indice == _seleccion)
		boton.accessibility_name = "Fragmento %d en posición %d" % [_orden[indice] + 1, indice + 1]


func _finalizar(resultado: String) -> void:
	if not _resultado.is_empty():
		return

	_resultado = resultado
	_salir.disabled = true
	_reiniciar.text = "Volver a jugar"
	for pieza in _piezas:
		pieza.set_pressed_no_signal(false)
		pieza.disabled = true

	if resultado == "victoria":
		_tablero.hide()
		_credencial_armada.show()
		_estado("Credencial reconstruida.", COLOR_ACIERTO)
		_estado_acceso.text = "TARJETA RECUPERADA"
		_estado_acceso.add_theme_color_override(&"font_color", COLOR_ACIERTO)
		_mensaje_acceso.text = "La tarjeta está lista para el lector del último búnker."
	else:
		_estado("Abandonaste el rompecabezas.", COLOR_SECUNDARIO)

	if _reiniciar.visible:
		_reiniciar.grab_focus()
	terminado.emit(resultado)


func _estado(mensaje: String, color: Color) -> void:
	_indicacion.text = mensaje
	_indicacion.add_theme_color_override(&"font_color", color)
