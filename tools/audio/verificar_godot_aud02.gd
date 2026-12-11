extends SceneTree

## Verificación headless en Godot 4.7.2 para AUD-02.
## Comprueba los 14 OGG de AUD-01 + los 37 OGG nuevos de AUD-02 (51 en total),
## el layout de buses, OrquestadorAud02 (crossfades, combate y pasos) y escaparate_aud02.tscn.

func _initialize() -> void:
	var esc := load("res://escaparate/aud_02/escaparate_aud02.tscn") as PackedScene
	if esc == null:
		push_error("AUD-02: No se pudo cargar escaparate_aud02.tscn")
		quit(1)
		return

	var inst := esc.instantiate()
	root.add_child(inst)
	await process_frame

	# Verificar los 6 buses esperados
	for bus_nombre in [&"Master", &"Musica", &"Ambiente", &"SFX", &"UI", &"Sintonia"]:
		if AudioServer.get_bus_index(bus_nombre) == -1:
			push_error("AUD-02: Falta el bus " + String(bus_nombre))
			quit(1)
			return

	var total := 0
	for cat_path in ["res://assets/audio/aud_01/catalogo_fase1.json", "res://assets/audio/aud_02/catalogo_fase2.json"]:
		var f := FileAccess.open(cat_path, FileAccess.READ)
		if f == null:
			push_error("AUD-02: No se pudo abrir " + cat_path)
			quit(1)
			return
		var parsed: Variant = JSON.parse_string(f.get_as_text())
		if not (parsed is Array):
			push_error("AUD-02: JSON inválido en " + cat_path)
			quit(1)
			return
		for entrada in parsed:
			var ruta := "res://" + str(entrada.get("ogg_godot", ""))
			var stream := load(ruta) as AudioStreamOggVorbis
			if stream == null:
				push_error("AUD-02: Fallo cargando OGG: " + ruta)
				quit(1)
				return
			var esperado := float(entrada.get("duracion_s", 0.0))
			if absf(stream.get_length() - esperado) > 0.25:
				push_error("AUD-02: Duración fuera de rango en %s (%.2f vs %.2f)" % [ruta, stream.get_length(), esperado])
				quit(1)
				return
			if stream.loop != bool(entrada.get("bucle", false)):
				push_error("AUD-02: Loop incorrecto en " + ruta)
				quit(1)
				return
			total += 1

	# Ejercitar el orquestador en contexto, combate y pasos
	var orq: Node = inst.get("_orq")
	orq.cambiar_contexto("exterior", 0.05, true)
	await process_frame
	for ev in [&"impulso", &"preparacion", &"contacto", &"aro_suelo"]:
		orq.al_marca_combate(ev, 0)
		await process_frame
	orq.cancelar_combate()
	orq.al_cuadro_cartografo(&"caminar_este", 0, true, "earth")
	await process_frame
	orq.al_cuadro_cartografo(&"caminar_este", 3, true, "concrete")
	await process_frame
	orq.reproducir_ui(&"confirmar")
	await process_frame
	orq.reproducir_sintonia(&"refugio_07")
	await process_frame
	inst.call("_detener_todo")
	await process_frame
	inst.queue_free()
	await process_frame
	await process_frame
	print("[GODOT OK] AUD-02 verificado: %d pistas OGG, 6 buses, orquestador y escaparate sin errores." % total)
	quit(0)
