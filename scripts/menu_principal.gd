extends Control

signal partida_solicitada(escena: PackedScene, probar_dados: bool)

@export_file("*.tscn") var ruta_partida := "res://scenes/jugabilidad.tscn"

@onready var _jugar: Button = %Jugar
@onready var _probar_dados: Button = %ProbarDados
@onready var _salir: Button = %Salir
@onready var _cortina: ColorRect = $Cortina
@onready var _video: VideoStreamPlayer = $VideoFondo

var _cargando_partida := false


func _ready() -> void:
	MusicaFondo.reproducir(MusicaFondo.Pista.MENU)
	_probar_dados.visible = OS.is_debug_build()
	_jugar.grab_focus()
	if DisplayServer.get_name() != "headless":
		await RenderingServer.frame_post_draw
	if not _jugar.disabled:
		_reproducir_video()
	await get_tree().create_timer(0.20).timeout
	if not _jugar.disabled:
		_solicitar_partida()


func _iniciar_partida(probar_dados := false) -> void:
	if _jugar.disabled or (probar_dados and not _probar_dados.visible):
		return

	var boton := _probar_dados if probar_dados else _jugar
	var texto := boton.text
	_jugar.disabled = true
	_probar_dados.disabled = true
	_salir.disabled = true
	boton.text = "CARGANDO…"
	_video.paused = true

	var error := _solicitar_partida()
	if error != OK:
		_restablecer_menu(boton, texto, error_string(error))
		return
	while ResourceLoader.load_threaded_get_status(ruta_partida) == ResourceLoader.THREAD_LOAD_IN_PROGRESS:
		await get_tree().process_frame
	var escena := ResourceLoader.load_threaded_get(ruta_partida) as PackedScene
	_cargando_partida = false
	if escena == null:
		_restablecer_menu(boton, texto, "No se pudo cargar la escena.")
		return

	var fundido := create_tween()
	fundido.tween_property(_cortina, "modulate:a", 1.0, 0.22)
	await fundido.finished

	if partida_solicitada.has_connections():
		partida_solicitada.emit(escena, probar_dados)
		return

	var partida := escena.instantiate()
	partida.probar_dados = probar_dados
	error = get_tree().change_scene_to_node(partida)
	if error != OK:
		partida.free()
		_restablecer_menu(boton, texto, error_string(error))


func _solicitar_partida() -> Error:
	if _cargando_partida:
		return OK
	var error := ResourceLoader.load_threaded_request(ruta_partida, "PackedScene")
	_cargando_partida = error == OK
	return error


func _reproducir_video() -> void:
	_video.paused = false
	if not _video.is_playing():
		_video.play()
	_video.show()


func _restablecer_menu(boton: Button, texto: String, motivo: String) -> void:
	push_error("No se pudo abrir Jugabilidad. %s" % motivo)
	_cortina.modulate.a = 0.0
	boton.text = texto
	_jugar.disabled = false
	_probar_dados.disabled = false
	_salir.disabled = false
	_reproducir_video()
	boton.grab_focus()


func _cerrar_juego() -> void:
	get_tree().quit()
