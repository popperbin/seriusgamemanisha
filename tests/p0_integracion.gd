extends Node

## INT-04 · P0 de Contención y control del Cartógrafo sobre Jugabilidad.
## `godot --headless --fixed-fps 60 res://tests/p0_integracion.tscn` → `P0 OK`.

const JUGABILIDAD := "res://scenes/jugabilidad.tscn"

var fallos := 0


func _ready() -> void:
	get_tree().create_timer(120).timeout.connect(func():
		printerr("P0 tiempo agotado")
		get_tree().quit(1))
	ejecutar.call_deferred()


func comprobar(condicion: bool, texto: String) -> void:
	print(("  ok · " if condicion else "  FALLA · ") + texto)
	fallos += int(not condicion)


func cuadros(n := 3) -> void:
	for i in n:
		await get_tree().physics_frame


func nueva_partida() -> Node:
	var partida: Node = load(JUGABILIDAD).instantiate()
	add_child(partida)
	await cuadros(4)
	return partida


func preparar_contencion(partida: Node) -> void:
	var mochila = partida.get_node("Mochila")
	mochila.guardar_objeto(&"tarjeta_bunker_final", "Tarjeta de acceso", null)
	var sup = Expedicion.supervivencia
	sup.salir_del_almacen()
	sup.salir_del_laboratorio()
	partida.get_node("Player").global_position = partida._contencion.global_position
	await cuadros(4)
	sup.sed = 100.0
	sup.resistencia = 100.0
	sup.cambiado.emit()
	partida._solicitar_entrada()
	await get_tree().create_timer(1.2).timeout


func ejecutar() -> void:
	print("· Rumbos del Cartógrafo")
	var partida := await nueva_partida()
	var actor: AnimatedSprite2D = partida.get_node("Player/Cartografo")
	var rumbos := {"mover_arriba": "norte", "mover_abajo": "sur", "mover_izquierda": "oeste", "mover_derecha": "este"}
	for tecla: String in rumbos:
		Input.action_press(tecla)
		await cuadros(4)
		comprobar(actor.animation == "caminar_" + rumbos[tecla], "camina al " + rumbos[tecla])
		Input.action_release(tecla)
		await cuadros(4)
		comprobar(actor.animation == "reposo_" + rumbos[tecla], "reposo al " + rumbos[tecla])
	comprobar(actor.texture_filter == CanvasItem.TEXTURE_FILTER_NEAREST, "Cartógrafo con muestreo NEAREST")
	# INT-05: lo que debe ser entero es la escala en pantalla (sprite × zoom de la cámara).
	var en_pantalla: float = partida.get_node("Player/Cartografo").scale.x * partida.get_node("Player/Camera2D").zoom.x
	comprobar(is_equal_approx(en_pantalla, roundf(en_pantalla)), "Cartógrafo a escala entera en pantalla (%.2f)" % en_pantalla)

	print("· Contención: abandono")
	await preparar_contencion(partida)
	var dados = partida.get_node("Minijuegos")._activo
	comprobar(dados != null, "combate abierto")
	dados._resolver_turno(1, 6, false)
	await cuadros(2)
	dados._abandonar()
	await get_tree().create_timer(1.5).timeout
	comprobar(partida._bunquer_activo == null, "la retirada voluntaria vuelve al mapa")
	comprobar(Expedicion.supervivencia.salud < 100.0 and Expedicion.supervivencia.salud > 1.0, "la retirada conserva la salud del combate")
	comprobar(Expedicion.derrotas_contencion == 0, "abandonar no cuenta como derrota")
	partida.queue_free()
	await cuadros(2)

	print("· Contención: victoria")
	partida = await nueva_partida()
	await preparar_contencion(partida)
	dados = partida.get_node("Minijuegos")._activo
	for i in 6:
		if not dados._resultado.is_empty():
			break
		dados._resolver_turno(6, 1, false)
		await cuadros(2)
	comprobar(dados._resultado == "victoria", "victoria tras tres golpes")
	await get_tree().create_timer(1.4).timeout
	dados.obtener_boton_salida().pressed.emit()
	await get_tree().create_timer(0.4).timeout
	comprobar(partida.get_node("Mochila").tiene_objeto(&"senal_sia"), "la victoria entrega la señal de SIA")
	partida.queue_free()
	await cuadros(2)

	print("· Contención: impulso con energía")
	partida = await nueva_partida()
	await preparar_contencion(partida)
	dados = partida.get_node("Minijuegos")._activo
	var energia_antes: int = dados._energia_disponible()
	dados._tirar(true)
	await get_tree().create_timer(1.2).timeout
	comprobar(dados.obtener_energia_gastada() > 0 and dados._energia_disponible() < energia_antes, "el impulso consume energía")
	partida.queue_free()
	await cuadros(2)

	if fallos == 0:
		print("P0 OK")
	else:
		printerr("P0 FALLÓ · %d" % fallos)
	MusicaFondo.salir(1 if fallos else 0)
