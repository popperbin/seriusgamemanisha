extends Node2D

signal cerrado(resultado: String)
signal partida_terminada(victoria: bool)

const Cartas := preload("res://scripts/parejas/tablero.gd")
const Bunquer := preload("res://scripts/bunquer.gd")
const Rompecabezas := preload("res://scripts/rompecabezas/rompecabezas.gd")
const Mochila := preload("res://scripts/mochila.gd")
const Dados := preload("res://scripts/dados/capa_dados.gd")
const Supervivencia := preload("res://scripts/supervivencia.gd")
const TIEMPO_RESCATE := 1.8
const TIEMPO_REMATE := 1.2

var prueba_local_activa := false
var _activo: CanvasLayer
var _picking_previo := false
var _resultado := ""


func _enter_tree() -> void:
	var capas: Array[CanvasLayer] = []
	var cantidad_visibles := 0
	for hijo in get_children():
		if hijo is CanvasLayer:
			capas.append(hijo)
			cantidad_visibles += int(hijo.visible)

	if cantidad_visibles > 1:
		push_warning("Para probar un minijuego, deja visible una sola capa dentro de Minijuegos.")

	prueba_local_activa = cantidad_visibles == 1
	for capa in capas:
		var activa := prueba_local_activa and capa.visible
		capa.visible = activa
		capa.process_mode = Node.PROCESS_MODE_INHERIT if activa else Node.PROCESS_MODE_DISABLED


func abrir(bunquer: Bunquer, mochila: Mochila, supervivencia: Supervivencia) -> bool:
	if prueba_local_activa or is_instance_valid(_activo) or bunquer.minijuego == null:
		return false

	var capa = bunquer.minijuego.instantiate()
	_activo = capa
	_resultado = ""
	capa.name = "MinijuegoActivo"
	_picking_previo = get_viewport().physics_object_picking
	var cartas := capa as Cartas
	if cartas != null:
		cartas.suministro_recuperado.connect(mochila.guardar_objeto)
	var dados := capa as Dados
	if dados != null:
		dados.salud_inicial = supervivencia.salud / Supervivencia.MAXIMO
	add_child(capa)
	capa.configurar_prueba_local(false)

	var boton: Button = capa.obtener_boton_salida()
	boton.text = "Volver al mapa"
	if not capa is Dados:
		boton.pressed.connect(_cerrar, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	capa.terminado.connect(_mostrar_resultado.bind(boton, mochila, supervivencia), CONNECT_ONE_SHOT)
	return true


func _mostrar_resultado(resultado: String, boton: Button, mochila: Mochila, supervivencia: Supervivencia) -> void:
	_resultado = resultado
	var dados := _activo as Dados
	if dados != null:
		if resultado == "derrota":
			_resolver_derrota_contencion(dados, boton, supervivencia)
			return
		match resultado:
			"abandono":
				var salud_en_combate := dados.obtener_fraccion_salud() * Supervivencia.MAXIMO
				supervivencia.actualizar_salud(minf(supervivencia.salud, salud_en_combate))
				_cerrar.call_deferred()
				return
			"victoria":
				_preparar_salida_contencion(boton)
				return

	var rompecabezas := _activo as Rompecabezas
	if resultado == "victoria" and rompecabezas != null:
		mochila.guardar_objeto(rompecabezas.obtener_recompensa(), "Tarjeta de acceso", rompecabezas.imagen_credencial)
	if resultado != "abandono":
		boton.disabled = false
		boton.grab_focus()


func _resolver_derrota_contencion(dados: Dados, boton: Button, supervivencia: Supervivencia) -> void:
	if not supervivencia.registrar_derrota_contencion():
		await get_tree().create_timer(TIEMPO_REMATE, false).timeout
		_retirar_activo()
		partida_terminada.emit(false)
		return

	dados.mostrar_retirada()
	boton.text = "Volviendo al búnker…"
	await get_tree().create_timer(TIEMPO_RESCATE, false).timeout
	if is_instance_valid(dados) and _activo == dados:
		_cerrar()


func _preparar_salida_contencion(boton: Button) -> void:
	await get_tree().create_timer(TIEMPO_REMATE, false).timeout
	boton.disabled = false
	boton.pressed.connect(_cerrar, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	boton.grab_focus()


func _cerrar() -> void:
	_retirar_activo()
	cerrado.emit(_resultado)


func _retirar_activo() -> void:
	_activo.hide()
	_activo.process_mode = Node.PROCESS_MODE_DISABLED
	_activo.queue_free()
	_activo = null
	get_viewport().physics_object_picking = _picking_previo
