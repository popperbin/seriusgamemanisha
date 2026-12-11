extends Node2D

signal cerrado
signal reinicio_solicitado

const Cartas := preload("res://scripts/parejas/tablero.gd")
const Rompecabezas := preload("res://scripts/rompecabezas/rompecabezas.gd")
const Mochila := preload("res://scripts/mochila.gd")
const Dados := preload("res://scripts/dados/capa_dados.gd")
const TIEMPO_RESCATE := 1.8

var prueba_local_activa := false
var _activo: CanvasLayer
var _picking_previo := false
var _reintento_contencion_usado := false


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


func abrir(escena: PackedScene, mochila: Mochila) -> bool:
	if prueba_local_activa or is_instance_valid(_activo) or escena == null:
		return false

	var capa = escena.instantiate()
	_activo = capa
	capa.name = "MinijuegoActivo"
	_picking_previo = get_viewport().physics_object_picking
	var cartas := capa as Cartas
	if cartas != null:
		cartas.suministro_recuperado.connect(mochila.guardar_objeto)
	add_child(capa)
	capa.configurar_prueba_local(false)

	var boton: Button = capa.obtener_boton_salida()
	boton.text = "Volver al mapa"
	boton.pressed.connect(_cerrar, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	capa.terminado.connect(_mostrar_resultado.bind(boton, mochila), CONNECT_ONE_SHOT)
	return true


func _mostrar_resultado(resultado: String, boton: Button, mochila: Mochila) -> void:
	var dados := _activo as Dados
	if resultado == "derrota" and dados != null:
		_resolver_derrota_contencion(dados, boton, mochila)
		return

	var rompecabezas := _activo as Rompecabezas
	if resultado == "victoria" and rompecabezas != null:
		mochila.guardar_objeto(rompecabezas.obtener_recompensa(), "Tarjeta de acceso", rompecabezas.imagen_credencial)
	if resultado != "abandono":
		boton.disabled = false
		boton.grab_focus()


func _resolver_derrota_contencion(dados: Dados, boton: Button, mochila: Mochila) -> void:
	if not _reintento_contencion_usado and mochila.consumir_objeto(Cartas.BOTIQUIN):
		_reintento_contencion_usado = true
		dados.mostrar_consecuencia_derrota("Usaste el botiquín. Te queda un último intento.", false)
		boton.text = "Volviendo al búnker…"
		await get_tree().create_timer(TIEMPO_RESCATE, false).timeout
		if is_instance_valid(dados) and _activo == dados:
			_cerrar()
		return

	var mensaje := "La criatura te derrotó y no tienes un botiquín."
	if _reintento_contencion_usado:
		mensaje = "La criatura te derrotó en el último intento."
	dados.mostrar_consecuencia_derrota(mensaje, true)
	boton.text = "Iniciar nueva partida"
	boton.pressed.disconnect(_cerrar)
	boton.pressed.connect(reinicio_solicitado.emit, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	boton.disabled = false
	boton.grab_focus()


func _cerrar() -> void:
	_activo.hide()
	_activo.process_mode = Node.PROCESS_MODE_DISABLED
	_activo.queue_free()
	_activo = null
	get_viewport().physics_object_picking = _picking_previo
	cerrado.emit()
