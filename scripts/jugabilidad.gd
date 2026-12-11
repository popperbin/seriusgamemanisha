extends Node2D

signal menu_solicitado

const Bunquer := preload("res://scripts/bunquer.gd")
const Cartas := preload("res://scripts/parejas/tablero.gd")
const AccesoBunquer := preload("res://scripts/acceso_bunquer.gd")
const Minijuegos := preload("res://scripts/minijuegos.gd")
const Minimapa := preload("res://scripts/minimapa.gd")
const Mochila := preload("res://scripts/mochila.gd")
const MochilaHUD := preload("res://scripts/mochila_hud.gd")
const Rompecabezas := preload("res://scripts/rompecabezas/rompecabezas.gd")
const RadioHUD := preload("res://scripts/radio_hud.gd")
const Supervivencia := preload("res://scripts/supervivencia.gd")
const SupervivenciaHUD := preload("res://scripts/supervivencia_hud.gd")
const FinalPartida := preload("res://scenes/ui/final_partida.tscn")
const SENAL_SIA := &"senal_sia"
const ICONO_SENAL := preload("res://assets/art_rev_02/equipo/radio.png")
const MENSAJE_INICIAL := "Aquí estación central SIA. Si alguien recibe este mensaje, todavía estamos a tiempo. Restablezcan la conexión. No dejen que esta sea nuestra última señal."
const VOZ_INICIAL := preload("res://assets/audio/radio/r00_emergencia.ogg")
const AVISO_BOTIQUIN := "Usa el botiquín de la mochila para recuperarte."
const AVISO_ULTIMA_OPORTUNIDAD := "Esta es tu última oportunidad para derrotar al Confinado."

var probar_dados := false

@onready var _player: CharacterBody2D = $Player
@onready var _colision_jugador: CollisionShape2D = $Player/CollisionShape2D
@onready var _hud: CanvasLayer = $HUD
@onready var _minimapa: Minimapa = $HUD/MarcoMinimapa/Minimapa
@onready var _minijuegos: Minijuegos = $Minijuegos
@onready var _mochila: Mochila = $Mochila
@onready var _mochila_hud: MochilaHUD = $HUD/MochilaHUD
@onready var _supervivencia_hud: SupervivenciaHUD = $HUD/SupervivenciaHUD
@onready var _bunqueres: Array[Node] = $Bunqueres.get_children()
@onready var _almacen: Bunquer = $Bunqueres/Almacen
@onready var _laboratorio: Bunquer = $Bunqueres/Laboratorio
@onready var _contencion: Bunquer = $Bunqueres/Contencion
@onready var _estacion: Bunquer = $Bunqueres/EstacionSIA
@onready var _acceso: AccesoBunquer = $AccesoBunquer
@onready var _radio: RadioHUD = $RadioHUD

var _supervivencia: Supervivencia
var _cercano: Bunquer
var _bunquer_activo: Bunquer
var _destino_desgaste: Bunquer
var _avisar_reintento := false


func _ready() -> void:
	# INT-04: cada partida parte de un estado limpio en el autoload `Expedicion`.
	_supervivencia = Expedicion.reiniciar()
	_player.pisada.connect(MusicaFondo.marca)
	_radio.epilogo_terminado.connect(_mostrar_final.bind(true), CONNECT_ONE_SHOT)
	_minijuegos.cerrado.connect(_volver_al_mapa)
	_minijuegos.partida_terminada.connect(_mostrar_final, CONNECT_ONE_SHOT)
	_radio.lectura_cambiada.connect(_al_cambiar_lectura)
	_mochila.contenido_cambiado.connect(_actualizar_supervivencia)
	_mochila_hud.supervivencia = _supervivencia
	_supervivencia.cambiado.connect(_actualizar_supervivencia)
	_supervivencia_hud.abrir_mochila.pressed.connect(_mochila_hud.abrir)
	_acceso.entrada_solicitada.connect(_solicitar_entrada)
	_actualizar_supervivencia()
	if _minijuegos.prueba_local_activa:
		_hud.hide()
		_player.set_physics_process(false)
		set_physics_process(false)
	else:
		_radio.habilitar(true)
		MusicaFondo.contexto("exterior")
		if probar_dados and OS.is_debug_build():
			_preparar_prueba_dados.call_deferred()
		else:
			var primer_paso := "Primer objetivo · %s\nMuévete con WASD o las flechas y sigue la ruta del minimapa para recuperar suministros. Pulsa Intro al llegar a la entrada." % _almacen.titulo
			_radio.recibir_inicio(MENSAJE_INICIAL, primer_paso, VOZ_INICIAL)


func _physics_process(_delta: float) -> void:
	if _radio.esta_leyendo():
		return
	if _destino_desgaste != null:
		_supervivencia.recorrer_exterior(_distancia_de_llegada(_destino_desgaste))
	var entrada: Bunquer
	for bunquer: Bunquer in _bunqueres:
		if bunquer.overlaps_body(_player):
			entrada = bunquer
			break

	if entrada == _cercano:
		return
	if _cercano != null:
		_cercano.resaltar_entrada(false)
	_cercano = entrada
	if _cercano == _contencion and _supervivencia.almacen_completado and _tiene_tarjeta():
		_destino_desgaste = null
		_supervivencia.llegar_a_contencion()
		_mochila_hud.actualizar_acciones()
	_actualizar_aviso_entrada()


func _distancia_de_llegada(destino: Bunquer) -> float:
	var tamano := _colision_jugador.shape.get_rect().size * _colision_jugador.global_scale.abs()
	var alcance := destino.radio_entrada() + tamano.length() * 0.5
	var distancia := _colision_jugador.global_position.distance_to(destino.global_position)
	return maxf(distancia - alcance, 0.0)


func _iniciar_tramo_supervivencia() -> void:
	if not _supervivencia.almacen_completado:
		return
	var hacia_contencion := _supervivencia.laboratorio_completado
	_destino_desgaste = _contencion if hacia_contencion else _laboratorio
	var nivel_destino := Supervivencia.NIVEL_AL_LLEGAR_A_CONTENCION if hacia_contencion else Supervivencia.NIVEL_AL_LLEGAR_AL_LABORATORIO
	_supervivencia.iniciar_tramo_exterior(_distancia_de_llegada(_destino_desgaste), nivel_destino)


func _unhandled_input(event: InputEvent) -> void:
	if not is_physics_processing() or _cercano == null or _mochila_hud.esta_abierta() or _radio.esta_leyendo():
		return
	if not event.is_action_pressed(&"entrar_bunquer"):
		return

	get_viewport().set_input_as_handled()
	_solicitar_entrada()


func _solicitar_entrada() -> void:
	if not is_physics_processing() or _cercano == null or _radio.esta_leyendo():
		return
	if not _cercano.overlaps_body(_player) or not _bloqueo_entrada(_cercano).is_empty():
		return
	if _cercano == _estacion:
		_transmitir_senal()
	else:
		_abrir_bunquer(_cercano)


func _preparar_prueba_dados() -> void:
	_player.global_position = _contencion.global_position
	_player.get_node("Camera2D").reset_smoothing()
	_mochila.guardar_objeto(Rompecabezas.TARJETA_BUNKER_FINAL, "Tarjeta de acceso", null)
	_mochila.guardar_objeto(Cartas.BOTIQUIN, "Botiquín", null)
	_mochila.guardar_objeto(&"agua", "Agua", null)
	_mochila.guardar_objeto(&"inyeccion", "Inyección", null)
	_supervivencia.salir_del_almacen()
	_supervivencia.salir_del_laboratorio()
	_supervivencia.llegar_a_contencion()
	_supervivencia.usar(_mochila, &"agua")
	_supervivencia.usar(_mochila, &"inyeccion")
	_abrir_bunquer(_contencion)


func _abrir_bunquer(destino: Bunquer) -> void:
	_detener_exploracion()
	await _acceso.cerrar_compuerta()
	var abierto := _minijuegos.abrir(destino, _mochila, _supervivencia)
	if abierto:
		_bunquer_activo = destino
		_hud.hide()
		_acceso.ocultar(true)
		if destino == _contencion:
			_avisar_reintento = false
	await _acceso.abrir_compuerta()
	if not abierto:
		_volver_al_mapa()


func _transmitir_senal() -> void:
	_detener_exploracion()
	_acceso.indicar_transmision()
	Expedicion.senal_transmitida = true
	await get_tree().create_timer(0.8, false).timeout
	_acceso.ocultar(true)
	_hud.hide()
	_radio.reproducir_epilogo()


func _detener_exploracion() -> void:
	_mochila_hud.cerrar()
	_radio.habilitar(false)
	_player.detener()
	_player.set_physics_process(false)
	set_physics_process(false)


func _tiene_tarjeta() -> bool:
	return _mochila.tiene_objeto(Rompecabezas.TARJETA_BUNKER_FINAL)


func _bloqueo_entrada(bunquer: Bunquer) -> String:
	if bunquer == _estacion:
		return "" if _mochila.tiene_objeto(SENAL_SIA) else "Recupera la señal en Contención."
	if bunquer == _almacen and _supervivencia.almacen_completado:
		return "Ya recuperaste los suministros del Almacén."
	if bunquer == _laboratorio and _supervivencia.laboratorio_completado:
		return "Ya reconstruiste la tarjeta de acceso del Laboratorio."
	if bunquer.requiere_tarjeta and not _tiene_tarjeta():
		return "Consigue la tarjeta de acceso en el Laboratorio."
	if bunquer == _contencion:
		if _mochila.tiene_objeto(SENAL_SIA):
			return "Lleva la señal a la Estación SIA."
		if not _supervivencia.almacen_completado:
			return "Recupera los suministros del Almacén."
		if _necesita_botiquin():
			return AVISO_BOTIQUIN
		return _supervivencia.preparar_contencion()
	return ""


func _necesita_botiquin() -> bool:
	return _avisar_reintento and _supervivencia.salud < Supervivencia.MAXIMO and _mochila.tiene_objeto(Cartas.BOTIQUIN)


func _actualizar_aviso_entrada() -> void:
	if not is_physics_processing():
		return
	if _cercano == null:
		_acceso.ocultar()
		return
	var bloqueo := _bloqueo_entrada(_cercano)
	_cercano.resaltar_entrada(true, bloqueo.is_empty())
	_acceso.mostrar(_cercano, bloqueo)


func _actualizar_supervivencia() -> void:
	var aviso := _supervivencia.preparar_contencion()
	var necesita_objeto := not aviso.is_empty()
	if _avisar_reintento:
		necesita_objeto = _necesita_botiquin()
		aviso = AVISO_BOTIQUIN if necesita_objeto else AVISO_ULTIMA_OPORTUNIDAD
	elif aviso.is_empty() and _supervivencia.hambre < Supervivencia.MAXIMO:
		necesita_objeto = _mochila.tiene_objeto(&"barras") or _mochila.tiene_objeto(&"racion")
		aviso = "Tienes hambre. Come uno de tus alimentos." if necesita_objeto else "Tienes hambre. Busca alimento en el Almacén."
	if aviso.is_empty() and _mochila.tiene_objeto(SENAL_SIA):
		aviso = "Sigue el minimapa hasta la Estación SIA para transmitir la señal."
	_supervivencia_hud.actualizar(_supervivencia, aviso, necesita_objeto)
	_mochila_hud.indicar_uso_objeto(necesita_objeto)
	_actualizar_objetivo()
	_actualizar_aviso_entrada()


func _actualizar_objetivo() -> void:
	var siguiente := _almacen
	if _mochila.tiene_objeto(SENAL_SIA):
		siguiente = _estacion
	elif _supervivencia.almacen_completado:
		siguiente = _contencion if _tiene_tarjeta() else _laboratorio
	_minimapa.fijar_objetivo(siguiente)


func _volver_al_mapa(resultado := "") -> void:
	if resultado == "victoria":
		if _bunquer_activo != null and _bunquer_activo != _estacion:
			Expedicion.completar(String(_bunquer_activo.name).to_lower())
		if _bunquer_activo == _almacen:
			_supervivencia.salir_del_almacen()
			_iniciar_tramo_supervivencia()
		elif _bunquer_activo == _laboratorio:
			_supervivencia.salir_del_laboratorio()
			_iniciar_tramo_supervivencia()
		elif _bunquer_activo == _contencion:
			_mochila.guardar_objeto(SENAL_SIA, "Señal de SIA", ICONO_SENAL)
		if _bunquer_activo != null:
			_radio.recibir(_bunquer_activo)
	elif resultado == "derrota" and _bunquer_activo == _contencion:
		Expedicion.derrotas_contencion += 1
		_avisar_reintento = true
	_bunquer_activo = null
	MusicaFondo.reanudar_exterior()
	_hud.show()
	_radio.habilitar(true, resultado != "derrota")
	_player.set_physics_process(true)
	set_physics_process(true)
	_actualizar_supervivencia()


func _al_cambiar_lectura(leyendo: bool) -> void:
	if is_physics_processing():
		_player.detener()
		_player.set_physics_process(not leyendo)


func _mostrar_final(victoria: bool) -> void:
	_acceso.ocultar(true)
	_hud.hide()
	_minimapa.fijar_objetivo(null)
	_radio.apagar()
	var final := FinalPartida.instantiate()
	final.victoria = victoria
	if menu_solicitado.has_connections():
		final.menu_solicitado.connect(menu_solicitado.emit, CONNECT_ONE_SHOT)
	add_child(final)
