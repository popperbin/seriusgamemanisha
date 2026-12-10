extends SceneTree

func _initialize() -> void:
	revisar.call_deferred()

func foto(nombre: String) -> void:
	for i in 3: await process_frame
	if DisplayServer.get_name() != "headless":
		await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png("res://docs/art-ui-01/capturas/"+nombre+".png")

func revisar() -> void:
	var flujo = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(flujo)
	flujo.directorio()
	await foto("directorio")
	flujo.iniciar()
	flujo.escuchar("E01", 0)
	await foto("ingeniero")
	flujo.escuchar("E01", 2)
	await foto("refugio")
	var ok: bool = flujo.pantalla == "final" and flujo.leidos.is_empty()
	flujo.estado.completados.assign(["almacen","laboratorio"])
	flujo.estado.tarjeta = true
	flujo.exterior()
	flujo.acceso("contencion")
	flujo.jugar("contencion")
	flujo.juego._abandonar()
	await create_timer(1.2).timeout
	ok = ok and flujo.pantalla == "resultado" and flujo.panel.visible and not is_instance_valid(flujo.despedida)
	print("ART-UI-01 ", "OK" if ok else "FALLO")
	quit(0 if ok else 1)
