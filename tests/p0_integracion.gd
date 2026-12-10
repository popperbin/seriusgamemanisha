extends Node

const FLUJO := preload("res://scenes/core/flujo.tscn")
func _ready() -> void:
	# Un error de script o assert también debe producir salida de fallo en CI.
	get_tree().create_timer(30).timeout.connect(func(): get_tree().quit(1))
	ejecutar.call_deferred()

func ejecutar() -> void:
	var f := FLUJO.instantiate()
	add_child(f)
	var e = f.estado
	assert(f.caja.find_children("*", "Label", false, false).any(func(l): return l.text.begins_with("Versión ")))
	await captura("menu")
	f.ayuda()
	assert(f.pantalla == "ayuda")
	f.iniciar()
	await comprobar_gesto(f, "sorpresa", "intro")
	f.exterior()
	assert(f.pantalla == "exterior")
	var mapa: Node = f.mapa
	var jugador := mapa.find_child("CharacterBody2D", true, false) as CharacterBody2D
	var actor := mapa.find_child("Cartografo", true, false) as AnimatedSprite2D
	var rumbos := {"ui_up": "norte", "ui_down": "sur", "ui_left": "oeste", "ui_right": "este"}
	for tecla: String in rumbos:
		Input.action_press(tecla)
		for paso in 4:
			await get_tree().physics_frame
		assert(actor.animation == "caminar_" + rumbos[tecla])
		if tecla == "ui_right":
				await captura("exterior")
		Input.action_release(tecla)
		for paso in 4:
			await get_tree().physics_frame
		assert(actor.animation == "reposo_" + rumbos[tecla])
	var posicion := jugador.position
	var camara := mapa.find_child("Camera2D", true, false) as Camera2D
	assert(camara.enabled and mapa.visible)
	var avisos: Array[Node] = f.caja.find_children("*", "Button", false, false)
	var aviso := avisos[0] as Button
	assert(aviso.text == "Radio · 0 sin leer" and aviso.icon == preload("res://assets/parejas/radio.png"))
	var energia_visible := false
	for linea: Label in f.caja.find_children("*", "Label", false, false):
		energia_visible = energia_visible or linea.text.begins_with("Energía")
	assert(energia_visible)
	mapa.acceso.emit("laboratorio")
	await comprobar_gesto(f, "interaccion", "acceso")
	assert(not camara.enabled and not mapa.visible)
	assert(not e.entrar("laboratorio"))
	f.exterior()
	mapa.acceso.emit("almacen")
	f.jugar("almacen")
	f.juego.get_node("%Salir").pressed.emit()
	assert(f.pantalla == "resultado" and e.barras.agua == 50 and e.barras.salud == 60)
	f.exterior()
	assert(f.mapa == mapa and jugador.position == posicion and camara.enabled)
	for i in 4:
		mapa.acceso.emit("almacen")
		f.jugar("almacen")
		var tablero = f.juego
		var primera = tablero._cartas[0]
		var distinta = tablero._cartas[1]
		if primera.suministro == distinta.suministro:
			distinta = tablero._cartas[2]
		for intento in tablero.limite_intentos:
			primera.foco_teclado.pressed.emit()
			distinta.foco_teclado.pressed.emit()
			tablero.get_node("%Espera").timeout.emit()
		if i < 3:
			f.exterior()
	assert(f.pantalla == "derrota")
	await comprobar_gesto(f, "derrota", "derrota")
	for esperado in ["abandono", "derrota", "victoria"]:
		f.iniciar()
		assert(e.barras.energia == 60 and f.mochila.obtener_objetos().is_empty())
		f.exterior()
		f.mapa.acceso.emit("almacen")
		f.jugar("almacen")
		var tablero = f.juego
		await comprobar_encuadre(tablero, "almacen")
		for suministro in 6:
			for carta in tablero._cartas:
				if carta.suministro == suministro:
					carta.foco_teclado.pressed.emit()
		assert(f.mochila.obtener_objetos().size() == 6 and e.barras.agua == 75)
		assert(f.pantalla == "resultado" and f.recibidos == 0)
		f.exterior()
		f.ver_mochila()
		assert(f.caja.find_children("*", "TextureRect", true, false).size() == 6)
		await captura("mochila")
		f.exterior()
		f.radio()
		f.leer(0)
		await comprobar_gesto(f, "radio", "radio")
		assert(f.leidos == [0] and f.recibidos == 1)
		f.exterior()
		f.mapa.acceso.emit("laboratorio")
		f.jugar("laboratorio")
		var puzzle = f.juego
		await comprobar_encuadre(puzzle, "laboratorio")
		for indice in solucion_deslizante(puzzle._orden):
			assert(not puzzle._casillas[indice].disabled)
			puzzle._casillas[indice].pressed.emit()
		assert(e.tarjeta and e.barras.salud == 85 and f.pantalla == "resultado")
		f.exterior()
		f.mapa.acceso.emit("contencion")
		f.jugar("contencion")
		var dados = f.juego
		await comprobar_encuadre(dados, "contencion")
		assert(dados.energia_inicial == 30 and e.barras.energia == 30)
		# La semilla fija el azar. El botón ejecuta la tirada y la escena decide el resultado.
		var semilla := semilla_de_turno(esperado == "victoria")
		seed(semilla)
		dados.get_node("%TiradaImpulsada").pressed.emit()
		assert(dados.obtener_energia_gastada() == 5)
		assert(e.barras.energia == 30)
		if esperado == "abandono":
			dados.get_node("%Salir").pressed.emit()
		else:
			for ronda in 2:
				seed(semilla)
				dados.get_node("%TiradaNormal").pressed.emit()
		assert(dados._resultado == esperado and f.pantalla == "resultado")
		if esperado == "derrota":
				await comprobar_gesto(f, "dano", "dano")
		var saldo := 50 if esperado == "victoria" else 25
		assert(e.barras.energia == saldo and e.llave == (esperado == "victoria"))
		assert(e.barras.salud == (70 if esperado == "derrota" else 85))
		assert(not e.resolver(esperado, &"", 5) and e.barras.energia == saldo)
	f.exterior()
	f.epilogo()
	f.victoria()
	assert(f.pantalla == "victoria" and f.recibidos == 3)
	await comprobar_gesto(f, "victoria", "victoria")
	f.iniciar()
	assert(e.completados.is_empty() and f.leidos.is_empty() and f.recibidos == 0)
	f.queue_free()
	await get_tree().create_timer(1.5).timeout
	print("P0 OK: mochila, tarjeta, tres resultados reales de dados, energia, camara, radio y reinicio.")
	get_tree().quit()

# Busca una ruta sobre la disposición real del tablero sin modificar sus piezas.
func solucion_deslizante(inicial: Array[int]) -> Array:
	var cola := [inicial.duplicate()]
	var rutas := {inicial: []}
	for tablero: Array in cola:
		if tablero == [0, 1, 2, 3, 4, 5]:
			return rutas[tablero]
		var hueco := tablero.find(5)
		for i in 6:
			if absi(i % 3 - hueco % 3) + absi(floori(i / 3.0) - floori(hueco / 3.0)) != 1:
				continue
			var siguiente := tablero.duplicate()
			siguiente[hueco] = tablero[i]
			siguiente[i] = 5
			if not rutas.has(siguiente):
				rutas[siguiente] = rutas[tablero] + [i]
				cola.append(siguiente)
	assert(false, "Tablero sin solución")
	return []

func semilla_de_turno(gana: bool) -> int:
	for valor in 256:
		seed(valor)
		var jugador := randi_range(1, 6)
		var enemigo := randi_range(1, 6)
		if (gana and jugador > enemigo) or (not gana and jugador + 1 < enemigo):
			return valor
	assert(false, "Falta una semilla para el resultado solicitado")
	return 0

func comprobar_encuadre(capa: CanvasLayer, id: String) -> void:
	for i in 3:
		await get_tree().process_frame
	var marco := get_viewport().get_visible_rect().grow(1)
	for control: Control in capa.find_children("*", "Control", true, false):
		if control.is_visible_in_tree() and (control is Button or control is Label):
			var area := control.get_global_transform_with_canvas() * Rect2(Vector2.ZERO, control.size)
			assert(marco.encloses(area), "%s fuera del encuadre: %s %s" % [id, control.name, area])
	await captura(id)

func comprobar_gesto(flujo: Node, gesto: StringName, archivo: String) -> void:
	var actor := flujo.caja.find_child("Cartografo", true, false) as AnimatedSprite2D
	assert(actor and actor.animation == gesto)
	await captura(archivo)

func captura(id: String) -> void:
	var destino := OS.get_environment("MATNICHAN_CAPTURAS_P0")
	if destino.is_empty():
		return
	for i in 3:
		await get_tree().process_frame
	await RenderingServer.frame_post_draw
	assert(get_viewport().get_texture().get_image().save_png(destino.path_join(id + ".png")) == OK)
