extends SceneTree

## INT-04 · Mide salida PCM en los cinco buses con el orquestador unificado
## (`MusicaFondo`). Requiere un controlador de audio real (no Dummy).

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
	var audio := root.get_node("MusicaFondo")
	var ok: bool = await medir(&"Musica", audio.contexto.bind("menu"))
	ok = await medir(&"Ambiente", audio.contexto.bind("exterior")) and ok
	ok = await medir(&"Efectos", audio.marca.bind(&"contacto", 1)) and ok
	ok = await medir(&"Radio", audio.emisor.bind("refugio_07")) and ok
	ok = await medir(&"Master", audio.contexto.bind("victoria")) and ok
	print("Audio de partida ", "OK" if ok else "FALLO")
	audio.salir(0 if ok else 1)
