extends CharacterBody2D

## Controlador del Cartógrafo en el exterior.
## INT-04: combina el movimiento de Nicolain (037e0f1) con la corrección de
## orientación de INT-02 (cf9ffb7): el rumbo visual sale de la entrada del
## jugador, no de la velocidad real, para que deslizarse contra un muro no
## gire al personaje. Emite `pisada` en los cuadros de apoyo (0 y 3) para el
## orquestador de audio AUD-02.

signal pisada(evento: StringName, cuadro: int)

@export var velocidad: float = 220.0

@onready var _cartografo: AnimatedSprite2D = $Cartografo

var _rumbo := "sur"
var direccion_visual := Vector2.ZERO


func _ready() -> void:
	_cartografo.frame_changed.connect(_al_cambiar_cuadro)


func _physics_process(_delta: float) -> void:
	var direccion := Input.get_vector(&"mover_izquierda", &"mover_derecha", &"mover_arriba", &"mover_abajo")
	direccion_visual = direccion
	direccion.y *= 0.75
	velocity = direccion.normalized() * velocidad
	move_and_slide()

	if direccion_visual.is_zero_approx() or get_real_velocity().is_zero_approx():
		_cartografo.play("reposo_" + _rumbo)
		return

	if absf(direccion_visual.x) > absf(direccion_visual.y):
		_rumbo = "este" if direccion_visual.x > 0.0 else "oeste"
	else:
		_rumbo = "sur" if direccion_visual.y > 0.0 else "norte"
	_cartografo.play("caminar_" + _rumbo)


func detener() -> void:
	velocity = Vector2.ZERO
	direccion_visual = Vector2.ZERO
	_cartografo.play("reposo_" + _rumbo)


func _al_cambiar_cuadro() -> void:
	if is_physics_processing() and str(_cartografo.animation).begins_with("caminar_") and _cartografo.frame in [0, 3]:
		pisada.emit(&"paso", _cartografo.frame)
