extends Control

signal partida_solicitada(partida: Node)

@export_file("*.tscn") var ruta_partida := "res://scenes/jugabilidad.tscn"

@onready var _jugar: Button = %Jugar
@onready var _probar_dados: Button = %ProbarDados
@onready var _salir: Button = %Salir
@onready var _cortina: ColorRect = $Cortina



func _ready() -> void:
	MusicaFondo.reproducir(MusicaFondo.Pista.MENU)
	_probar_dados.visible = OS.is_debug_build()
	_jugar.grab_focus()


func _iniciar_partida(probar_dados := false) -> void:
	if _jugar.disabled or (probar_dados and not _probar_dados.visible):
		return

	var boton := _probar_dados if probar_dados else _jugar
	var texto := boton.text
	_jugar.disabled = true
	_probar_dados.disabled = true
	_salir.disabled = true
	boton.text = "CARGANDO…"

	var fundido := create_tween()
	fundido.tween_property(_cortina, "modulate:a", 1.0, 0.22)
	await fundido.finished
	await get_tree().process_frame

	# INT-04: carga síncrona tras la cortina. La precarga en hilo de 037e0f1
	# quedaba en THREAD_LOAD_IN_PROGRESS de forma intermitente (Godot 4.7.2,
	# preloads encadenados de la radio); bajo la cortina no se percibe la espera.
	var escena := load(ruta_partida) as PackedScene
	if escena == null:
		_restablecer_menu(boton, texto, "No se pudo cargar la escena.")
		return

	var partida := escena.instantiate()
	partida.probar_dados = probar_dados
	if partida_solicitada.has_connections():
		partida_solicitada.emit(partida)
		return

	var error := get_tree().change_scene_to_node(partida)
	if error != OK:
		partida.free()
		_restablecer_menu(boton, texto, error_string(error))


func _restablecer_menu(boton: Button, texto: String, motivo: String) -> void:
	push_error("No se pudo abrir Jugabilidad. %s" % motivo)
	_cortina.modulate.a = 0.0
	boton.text = texto
	_jugar.disabled = false
	_probar_dados.disabled = false
	_salir.disabled = false
	boton.grab_focus()


func _cerrar_juego() -> void:
	MusicaFondo.salir()
