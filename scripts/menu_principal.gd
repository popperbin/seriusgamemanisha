extends Control

const ESCENA_PARTIDA := "res://scenes/jugabilidad.tscn"

@onready var _jugar: Button = %Jugar
@onready var _salir: Button = %Salir
@onready var _cortina: ColorRect = $Cortina


func _ready() -> void:
	_jugar.grab_focus()


func _iniciar_partida() -> void:
	if _jugar.disabled:
		return

	_jugar.disabled = true
	_salir.disabled = true
	var fundido := create_tween()
	fundido.tween_property(_cortina, "modulate:a", 1.0, 0.45)
	await fundido.finished

	var error := get_tree().change_scene_to_file(ESCENA_PARTIDA)
	if error != OK:
		push_error("No se pudo abrir Jugabilidad. %s" % error_string(error))
		_cortina.modulate.a = 0.0
		_jugar.disabled = false
		_salir.disabled = false
		_jugar.grab_focus()


func _cerrar_juego() -> void:
	get_tree().quit()
