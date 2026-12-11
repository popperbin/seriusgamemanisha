extends SceneTree

func _initialize() -> void:
	probar.call_deferred()

func probar() -> void:
	var flujo = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(flujo)
	current_scene = flujo
	flujo.muestras_contencion()
	var revision = flujo.get_node("Muestras")
	var saldo = flujo.estado.barras.duplicate()
	for indice in 3:
		revision.botones[indice].pressed.emit()
		var textura: Texture2D = revision.muestra.texture
		var dimensiones := textura.get_size()
		assert(dimensiones == [Vector2(48,56),Vector2(56,56),Vector2(56,66)][indice])
		assert(revision.actores.heroe.sprite_frames.get_frame_texture("reposo_este",0).get_size() == Vector2(24,40))
		assert(revision.muestra.global_position == revision.actores.jefe.global_position)
		assert(revision.muestra.global_scale == Vector2(4,4))
		await process_frame
		if DisplayServer.get_name() != "headless":
			await RenderingServer.frame_post_draw
			var ruta := "res://docs/art-rev-01/muestras/contencion_%dx%d.png" % [dimensiones.x, dimensiones.y]
			assert(root.get_texture().get_image().save_png(ruta) == OK)
	revision.salir.emit()
	assert(flujo.pantalla == "menu" and saldo == flujo.estado.barras)
	print("MUESTRAS OK · tres selecciones, Cartógrafo 24×40, escala ×4, mismo suelo y saldo")
	flujo.queue_free()
	await process_frame
	var fin := Time.get_ticks_msec() + 1600
	while Time.get_ticks_msec() < fin:
		await process_frame
	quit()
