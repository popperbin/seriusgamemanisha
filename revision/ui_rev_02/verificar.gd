extends SceneTree

func _initialize() -> void:
	create_timer(20).timeout.connect(func(): quit(1))
	recorrer.call_deferred()

func tecla(codigo: Key) -> void:
	var entrada := InputEventKey.new()
	entrada.keycode = codigo
	for pulsada in [true, false]:
		entrada.pressed = pulsada
		root.push_input(entrada)
		await process_frame

func recorrer() -> void:
	var f = load("res://revision/ui_rev_02/exterior.tscn").instantiate()
	root.add_child(f)
	for i in 10: await process_frame
	var mini: Control = f.mapa.get_node("Minimapa")
	assert(not f.panel.get_global_rect().intersects(mini.get_global_rect()))
	for tamano in [Vector2i(960,540), Vector2i(1024,768), Vector2i(1280,720)]:
		root.size = tamano
		for i in 3: await process_frame
		assert(root.get_visible_rect().encloses(f.panel.get_global_rect()))
		assert(root.get_visible_rect().encloses(mini.get_global_rect()))
		assert(not f.panel.get_global_rect().intersects(mini.get_global_rect()))
	assert(root.gui_get_focus_owner() is Button)
	await tecla(KEY_F2)
	assert(f.pantalla == "mochila" and f.mochila.obtener_objetos().size() == 6)
	var primera := root.gui_get_focus_owner()
	await tecla(KEY_TAB)
	var segunda := root.gui_get_focus_owner() as Button
	assert(segunda != null and primera != segunda)
	await tecla(KEY_ENTER)
	assert(f.caja.get_child(2).text.ends_with(segunda.text))
	await tecla(KEY_ESCAPE)
	assert(f.pantalla == "exterior")
	await tecla(KEY_F3)
	assert(f.juego.get_node("%TiradaNormal").has_focus())
	await tecla(KEY_TAB)
	assert(f.juego.get_node("%TiradaImpulsada").has_focus())
	await tecla(KEY_TAB)
	assert(f.juego.get_node("%Salir").has_focus())
	await tecla(KEY_F4)
	assert(f.pantalla == "radio")
	await tecla(KEY_ENTER)
	assert(f.pantalla == "mensaje" and f.leidos == [0])
	await tecla(KEY_ESCAPE)
	assert(f.pantalla == "radio")
	await tecla(KEY_F1)
	f.ver_mochila()
	assert(f.mochila.obtener_objetos().is_empty() and root.gui_get_focus_owner().text == "Volver al exterior")
	print("UI-REV-02 OK · foco, teclado, minimapa, consulta, radio y cambio de muestra")
	f.queue_free()
	var plazo := Time.get_ticks_msec() + 1800
	while Time.get_ticks_msec() < plazo: await process_frame
	quit()
