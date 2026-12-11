extends Node2D

const Bunquer := preload("res://scripts/bunquer.gd")
const Minijuegos := preload("res://scripts/minijuegos.gd")
const Mochila := preload("res://scripts/mochila.gd")
const Rompecabezas := preload("res://scripts/rompecabezas/rompecabezas.gd")

@onready var _player: CharacterBody2D = $Player
@onready var _hud: CanvasLayer = $HUD
@onready var _minijuegos: Minijuegos = $Minijuegos
@onready var _mochila: Mochila = $Mochila
@onready var _bunqueres: Array[Node] = $Bunqueres.get_children()

var _cercano: Bunquer


func _ready() -> void:
	_minijuegos.cerrado.connect(_volver_al_mapa)
	_minijuegos.reinicio_solicitado.connect(_reiniciar_partida)
	_mochila.objeto_guardado.connect(_actualizar_aviso_entrada.unbind(1))
	if _minijuegos.prueba_local_activa:
		_hud.hide()
		_player.set_physics_process(false)
		set_physics_process(false)


func _physics_process(_delta: float) -> void:
	var entrada: Bunquer
	for bunquer: Bunquer in _bunqueres:
		if bunquer.overlaps_body(_player):
			entrada = bunquer
			break

	if entrada == _cercano:
		return
	if _cercano != null:
		_cercano.mostrar_entrada(false)
	_cercano = entrada
	_actualizar_aviso_entrada()


func _unhandled_input(event: InputEvent) -> void:
	if not is_physics_processing() or _cercano == null or not event.is_action_pressed(&"entrar_bunquer"):
		return

	get_viewport().set_input_as_handled()
	if not _puede_entrar(_cercano):
		return
	if _minijuegos.abrir(_cercano.minijuego, _mochila):
		_hud.hide()
		_player.velocity = Vector2.ZERO
		_player.set_physics_process(false)
		set_physics_process(false)


func _puede_entrar(bunquer: Bunquer) -> bool:
	return not bunquer.requiere_tarjeta or _mochila.tiene_objeto(Rompecabezas.TARJETA_BUNKER_FINAL)


func _actualizar_aviso_entrada() -> void:
	if _cercano != null:
		_cercano.mostrar_entrada(true, _puede_entrar(_cercano))


func _volver_al_mapa() -> void:
	_hud.show()
	_player.set_physics_process(true)
	set_physics_process(true)


func _reiniciar_partida() -> void:
	var error := get_tree().reload_current_scene()
	if error != OK:
		push_error("No se pudo iniciar una nueva partida. %s" % error_string(error))
