extends Node

var f
var cuerpo: CharacterBody2D
var pasos := 0
var marcas: Array[StringName] = []

func _ready() -> void:
	iniciar.call_deferred()

func tecla(nombre: String, destino: float, eje: int) -> bool:
	var anterior: float = cuerpo.position[eje]
	Input.action_press(nombre)
	for i in 2200:
		await get_tree().physics_frame
		var actual: float = cuerpo.position[eje]
		if minf(anterior,actual)-1 <= destino and destino <= maxf(anterior,actual)+1:
			Input.action_release(nombre)
			await get_tree().physics_frame
			return true
		anterior = actual
	Input.action_release(nombre)
	push_error("Trayecto bloqueado en %s hacia %s" % [cuerpo.position,destino])
	return false

func caminar(destino: Vector2) -> bool:
	var dy := destino.y - cuerpo.position.y
	if absf(dy) > 2 and not await tecla("ui_down" if dy > 0 else "ui_up", destino.y, 1):
		return false
	var dx := destino.x - cuerpo.position.x
	if absf(dx) > 2 and not await tecla("ui_right" if dx > 0 else "ui_left", destino.x, 0):
		return false
	return true

func puerta(id: String) -> bool:
	var zona: Area2D = f.mapa.get_node("Accesos/"+id)
	var punto := zona.global_position
	# Llegar desde el camino libre delante de cada fachada.
	if not await caminar(Vector2(cuerpo.position.x, 960)): return false
	if not await caminar(Vector2(punto.x, 960)): return false
	if not await caminar(punto): return false
	for i in 3: await get_tree().physics_frame
	var boton := InputEventKey.new()
	boton.keycode = KEY_E
	boton.pressed = true
	Input.parse_input_event(boton)
	for i in 3: await get_tree().process_frame
	boton.pressed = false
	Input.parse_input_event(boton)
	print("Puerta ",id," · ",cuerpo.position," · ",f.pantalla)
	return f.pantalla == "entrada"

func iniciar() -> void:
	for bus in ["Musica","Ambiente","Radio","Efectos"]:
		assert(AudioServer.get_bus_index(bus) >= 0)
	var limite := get_tree().create_timer(240)
	var agotado := func(): get_tree().quit(1)
	limite.timeout.connect(agotado)
	f = load("res://scenes/core/flujo.tscn").instantiate()
	get_tree().root.add_child(f)
	get_tree().current_scene = f
	f.audio.marca.connect(func(evento, _cuadro):
		if evento == &"paso": pasos += 1
		elif evento not in marcas: marcas.append(evento)
	)
	# La biblioteca se prueba por los tres buses sin asignar una variante oficial.
	for i in 3:
		f.audio.variante = i
		f.audio.contexto("menu")
		assert(f.audio._musica_actual_id == f.audio.TEMAS[i])
	for institucion in ["sia","utopia"]:
		f.audio.muestra_institucion(institucion)
		assert(f.audio._ambiente_actual_id == institucion+"_espera" and f.audio._sintonia_player.playing)
	f.iniciar()
	f.exterior()
	cuerpo = f.mapa.get_node("CharacterBody2D")
	var mini = f.mapa.get_node("Minimapa")
	assert(mini.proyectar(Vector2.ZERO).is_equal_approx(mini.TAMANO/2))
	Input.action_press("ui_right")
	Input.action_press("ui_up")
	for i in 6: await get_tree().physics_frame
	assert(f.mapa.cartografo.animation == &"caminar_norte")
	Input.action_release("ui_up")
	Input.action_release("ui_right")
	for i in 4: await get_tree().physics_frame
	assert(f.mapa.cartografo.animation == &"reposo_norte")
	assert(mini.proyectar(cuerpo.position).x > mini.TAMANO.x / 2)
	assert(mini.proyectar(cuerpo.position).y < mini.TAMANO.y / 2)
	for id in ["almacen","laboratorio","contencion"]:
		if not await puerta(id):
			get_tree().quit(1)
			return
		f.jugar(id)
		assert(f.audio._musica_actual_id == ("contencion_combate" if id == "contencion" else id))
		var juego = f.juego
		match id:
			"almacen":
				for tipo in 6:
					for carta in juego._cartas:
						if carta.suministro == tipo: carta.foco_teclado.pressed.emit()
			"laboratorio":
				var prueba = load(get_script().resource_path.get_base_dir().path_join("p0_integracion.gd")).new()
				for indice in prueba.solucion_deslizante(juego._orden):
					juego._casillas[indice].pressed.emit()
				prueba.free()
			"contencion":
				juego._resolver_turno(1,4,true)
				await get_tree().create_timer(0.9).timeout
				juego._resolver_turno(3,3,false)
				await get_tree().create_timer(0.3).timeout
				for n in 3: juego._resolver_turno(6,1,false)
				await get_tree().create_timer(1.1).timeout
		assert(f.pantalla == "resultado" and f.panel.visible)
		f.exterior()
		if id == "almacen":
			f.ver_mochila()
			assert(f.mochila.obtener_objetos().size()==6)
			f.exterior()
			f.radio()
			f.leer(0)
			assert(f.audio._sintonia_player.stream.resource_path.ends_with("sia_firma_son02.ogg"))
			f.exterior()
		assert(not f.audio._sintonia_player.playing)
	assert(f.estado.llave and pasos > 0 and &"contacto" in marcas and &"aro_suelo" in marcas)
	# Chocar contra el edificio desde la puerta. El cuerpo debe detenerse.
	Input.action_press("ui_up")
	for i in 36: await get_tree().physics_frame
	Input.action_release("ui_up")
	assert(cuerpo.get_slide_collision_count() > 0)
	f.epilogo()
	f.escuchar("E01",1)
	f.escuchar("E01",2)
	f.victoria()
	f.iniciar()
	assert(f.estado.completados.is_empty() and f.leidos.is_empty())
	limite.timeout.disconnect(agotado)
	f.queue_free()
	f = null
	var liberar_hasta := Time.get_ticks_msec() + 1600
	while Time.get_ticks_msec() < liberar_hasta:
		await get_tree().process_frame
	print("INT-02 OK · final · ",pasos," apoyos · marcas ",marcas)
	get_tree().quit()
