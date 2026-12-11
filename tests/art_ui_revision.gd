extends SceneTree

func _initialize() -> void:
	revisar.call_deferred()

func foto(nombre: String) -> void:
	for i in 3: await process_frame
	if DisplayServer.get_name() != "headless":
		await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png("res://docs/int-02/capturas/"+nombre+".png")

func canal_visible(flujo, origen: String, frecuencia: String) -> bool:
	var texto_esperado := origen + "     ·     CONVERSACION"
	var etiqueta_ok := false
	var dial_ok := false
	for nodo in flujo.caja.get_children():
		if nodo is Label and nodo.theme_type_variation == &"Lectura":
			etiqueta_ok = nodo.text == texto_esperado
		if nodo.get_script() == flujo.DIAL:
			dial_ok = nodo.frecuencia == frecuencia
	return etiqueta_ok and dial_ok

func revisar() -> void:
	var flujo = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(flujo)
	flujo.directorio()
	await foto("directorio")
	flujo.iniciar()
	flujo.escuchar("E01", 0)
	var ok := canal_visible(flujo, "Ingeniero", "")
	await foto("ingeniero")
	flujo.escuchar("E01", 1)
	ok = canal_visible(flujo, "Ingeniero", "") and ok
	flujo.escuchar("E01", 2)
	await foto("refugio")
	ok = canal_visible(flujo, "Refugio 07     /     07.0", "07.0") and ok
	ok = ok and flujo.pantalla == "final" and flujo.leidos.is_empty()
	flujo.estado.completados.assign(["almacen","laboratorio"])
	flujo.estado.tarjeta = true
	flujo.exterior()
	flujo.acceso("contencion")
	flujo.jugar("contencion")
	flujo.juego._abandonar()
	await create_timer(1.2).timeout
	ok = ok and flujo.pantalla == "resultado" and flujo.panel.visible and not is_instance_valid(flujo.despedida)
	print("ART-UI-01 ", "OK" if ok else "FALLO")
	flujo.queue_free()
	flujo = null
	var fin := Time.get_ticks_msec() + 1600
	while Time.get_ticks_msec() < fin:
		await process_frame
	quit(0 if ok else 1)
