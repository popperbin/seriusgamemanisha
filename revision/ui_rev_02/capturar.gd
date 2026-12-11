extends SceneTree

const DIR := "res://docs/ui-rev-02/capturas/"
var fallos := 0

func _initialize() -> void:
	recorrer.call_deferred()

func foto(nombre: String) -> void:
	for i in 12: await process_frame
	await RenderingServer.frame_post_draw
	var imagen := root.get_texture().get_image()
	if imagen.get_size() != Vector2i(1280, 720) or imagen.save_png(DIR+nombre+".png") != OK:
		fallos += 1

func recorrer() -> void:
	for propuesta in [false, true]:
		for modo in ["exterior", "mochila", "contencion", "radio"]:
			seed(209)
			var f = load("res://revision/ui_rev_02/"+modo+".tscn").instantiate()
			f.propuesta = propuesta
			root.add_child(f)
			await foto(modo+("-despues" if propuesta else "-antes"))
			if modo == "radio":
				f.leer(0)
				await foto("sintonia"+("-despues" if propuesta else "-antes"))
			if modo == "exterior" and propuesta:
				f.ver_mochila()
				await foto("mochila-vacia")
				f.menu()
				await foto("menu-despues")
				f.iniciar()
				f.estado.llave = true
				f.epilogo()
				await foto("epilogo-despues")
				f.victoria()
				await foto("victoria-despues")
				f.iniciar()
				f.exterior()
				f.acceso("almacen")
				f.jugar("almacen")
				f.estado.barras.salud = 15
				f.resultado("derrota","almacen")
				await foto("derrota-despues")
			f.queue_free()
			await process_frame
	var flujo = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(flujo)
	await foto("menu")
	for zona in ["almacen", "laboratorio"]:
		flujo.iniciar()
		if zona == "laboratorio": flujo.estado.completados.assign(["almacen"])
		flujo.exterior()
		flujo.acceso(zona)
		flujo.jugar(zona)
		await foto(zona)
		flujo.estado.barras.salud = 15
		flujo.resultado("derrota", zona)
		if zona == "almacen": await foto("derrota")
	flujo.iniciar()
	flujo.estado.llave = true
	flujo.epilogo()
	await foto("epilogo")
	flujo.victoria()
	await foto("victoria")
	flujo.queue_free()
	await process_frame
	var liberar_hasta := Time.get_ticks_msec() + 1800
	while Time.get_ticks_msec() < liberar_hasta: await process_frame
	print("Capturas completadas. Errores: ", fallos)
	quit(1 if fallos else 0)
