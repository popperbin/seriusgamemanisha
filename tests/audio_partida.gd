extends SceneTree

# Medir la salida del mezclador de la partida en el reloj real del dispositivo.
func _initialize() -> void:
	probar.call_deferred()

func medir(bus: StringName, disparar: Callable) -> bool:
	var indice := AudioServer.get_bus_index(bus)
	if indice < 0:
		return false
	var captura := AudioEffectCapture.new()
	captura.buffer_length = 1.5
	var posicion := AudioServer.get_bus_effect_count(indice)
	AudioServer.add_bus_effect(indice, captura)
	disparar.call()
	await create_timer(1.1).timeout
	var pico := 0.0
	for muestra in captura.get_buffer(captura.get_frames_available()):
		pico = maxf(pico, maxf(absf(muestra.x), absf(muestra.y)))
	AudioServer.remove_bus_effect(indice, posicion)
	print("Bus ", bus, " · pico PCM ", pico)
	return pico > 0.00001

func probar() -> void:
	var flujo = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(flujo)
	current_scene = flujo
	var ok: bool = await medir(&"Musica", flujo.audio.contexto.bind("menu"))
	ok = await medir(&"Ambiente", flujo.audio.contexto.bind("exterior")) and ok
	ok = await medir(&"Efectos", flujo.audio.marca_actor.bind(&"contacto", 1)) and ok
	ok = await medir(&"Radio", flujo.escuchar.bind("E01", 2)) and ok
	ok = await medir(&"Master", flujo.audio.contexto.bind("victoria")) and ok
	flujo.queue_free()
	await create_timer(1.6).timeout
	print("Audio de partida ", "OK" if ok else "FALLO")
	quit(0 if ok else 1)
