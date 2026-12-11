extends SceneTree

var combate
var marcas: Array[StringName] = []

func _initialize() -> void:
	probar.call_deferred()

func probar() -> void:
	combate = load("res://scenes/arte/contencion/encuentro.tscn").instantiate()
	root.add_child(combate)
	current_scene = combate
	var actores = combate.get_node("Interfaz/EscenaActores")
	actores.marca_audio.connect(func(evento, _cuadro): marcas.append(evento))
	await create_timer(0.1).timeout
	if DisplayServer.get_name() != "headless":
		await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png("res://docs/int-02/capturas/encuentro.png")
	combate._resolver_turno(2, 2, false)
	await create_timer(0.35).timeout
	combate._resolver_turno(1, 4, true)
	await create_timer(0.85).timeout
	combate._resolver_turno(5, 2, false)
	await create_timer(0.35).timeout
	combate._resolver_turno(5, 2, false)
	combate._resolver_turno(5, 2, false)
	await create_timer(0.85).timeout
	var ok: bool = combate._resultado == "victoria" and combate.obtener_energia_gastada() == 5
	for requerida in ["defensa","impulso","preparacion","contacto","dano","derrota","aro_suelo"]:
		ok = ok and StringName(requerida) in marcas
	combate.get_node("%Reiniciar").pressed.emit()
	for i in 3: combate._resolver_turno(1, 6, false)
	await create_timer(0.75).timeout
	ok = ok and combate._resultado == "derrota" and actores.jefe.animation == &"victoria"
	combate.get_node("%Reiniciar").pressed.emit()
	combate.get_node("%Salir").pressed.emit()
	await create_timer(0.45).timeout
	ok = ok and combate._resultado == "abandono" and actores.jefe.animation == &"retirada"
	print("ART-ENM-02 ", "OK" if ok else "FALLO", " ", marcas)
	quit(0 if ok else 1)
