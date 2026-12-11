extends SceneTree

## Verificación headless en Godot 4.7.2 para AUD-01 (Fase 1).
## Comprueba que la escena del escaparate y los 14 recursos OGG Vorbis
## cargan correctamente con duración y configuración de bucle esperadas.

func _initialize() -> void:
	var escena_packed := load("res://escaparate/aud_01/escaparate_aud01.tscn") as PackedScene
	if escena_packed == null:
		push_error("AUD-01: No se pudo cargar escaparate_aud01.tscn")
		quit(1)
		return

	var instancia := escena_packed.instantiate()
	root.add_child(instancia)
	await process_frame

	var archivo := FileAccess.open("res://assets/audio/aud_01/catalogo_fase1.json", FileAccess.READ)
	if archivo == null:
		push_error("AUD-01: No se pudo abrir catalogo_fase1.json")
		quit(1)
		return
	var json_txt := archivo.get_as_text()
	var cat: Variant = JSON.parse_string(json_txt)
	if not (cat is Array) or cat.size() != 14:
		push_error("AUD-01: Catálogo inesperado en catalogo_fase1.json")
		quit(1)
		return

	for entrada in cat:
		var ruta := "res://" + str(entrada.get("ogg_godot", ""))
		var stream := load(ruta) as AudioStreamOggVorbis
		if stream == null:
			push_error("AUD-01: Fallo cargando OGG: " + ruta)
			quit(1)
			return
		var len_s := stream.get_length()
		var esperado := float(entrada.get("duracion_s", 0.0))
		if absf(len_s - esperado) > 0.25:
			push_error("AUD-01: Duración fuera de rango en %s (%.2f vs %.2f)" % [ruta, len_s, esperado])
			quit(1)
			return
		var bucle_esperado := bool(entrada.get("bucle", false))
		if stream.loop != bucle_esperado:
			push_error("AUD-01: Flag loop incorrecto en %s (%s vs %s)" % [ruta, str(stream.loop), str(bucle_esperado)])
			quit(1)
			return
		print("[GODOT OK] %s | %.2fs | loop=%s" % [str(entrada.get("id")), len_s, str(stream.loop)])

	instancia.queue_free()
	await process_frame
	print("[GODOT OK] Escaparate AUD-01 y 14 pistas verificados sin errores.")
	quit(0)
