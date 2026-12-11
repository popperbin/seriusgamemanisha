extends SceneTree

# Reproduce casos con dados conocidos usando la resolución del juego y el audio de partida.
var flujo
var marcas: Dictionary = {}

func _initialize() -> void:
	reproducir.call_deferred()

func entrar() -> void:
	flujo.iniciar()
	flujo.estado.completados.assign(["almacen", "laboratorio"])
	flujo.estado.tarjeta = true
	flujo.exterior()
	flujo.acceso("contencion")
	flujo.jugar("contencion")

func registrar(evento: StringName, cuadro: int) -> void:
	marcas[evento] = cuadro

func reproducir() -> void:
	flujo = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(flujo)
	current_scene = flujo
	flujo.audio.marca.connect(registrar)
	entrar()
	await create_timer(1.0).timeout
	flujo.juego._resolver_turno(3, 3, false)
	await create_timer(0.7).timeout
	flujo.juego._resolver_turno(1, 5, true)
	await create_timer(1.15).timeout
	for i in 3:
		flujo.juego._resolver_turno(6, 1, false)
		await create_timer(0.85).timeout
	await create_timer(0.8).timeout
	var correcto: bool = flujo.estado.llave and flujo.pantalla == "resultado"
	entrar()
	for i in 3:
		flujo.juego._resolver_turno(1, 6, false)
		await create_timer(0.95).timeout
	await create_timer(0.7).timeout
	entrar()
	await create_timer(0.65).timeout
	flujo.juego._abandonar()
	await create_timer(1.15).timeout
	for nombre in ["reposo", "impulso", "preparacion", "ataque", "dano", "defensa", "derrota", "victoria", "retirada"]:
		correcto = correcto and marcas.has(nombre)
	correcto = correcto and marcas.get(&"contacto") == 1 and marcas.get(&"aro_suelo") == 3
	print("ART-REV-01 ", "OK" if correcto else "FALLO", " · ", marcas)
	flujo.queue_free()
	flujo = null
	await process_frame
	if DisplayServer.get_name() == "headless":
		var liberar_hasta := Time.get_ticks_msec() + 1600
		while Time.get_ticks_msec() < liberar_hasta:
			await process_frame
	quit(0 if correcto else 1)
