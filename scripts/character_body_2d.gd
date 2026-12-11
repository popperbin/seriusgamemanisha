extends CharacterBody2D

@export var velocidad: float = 220.0

@onready var _cartografo: AnimatedSprite2D = $Cartografo

var _rumbo := "sur"


func _physics_process(_delta: float) -> void:
	var direccion := Input.get_vector(&"mover_izquierda", &"mover_derecha", &"mover_arriba", &"mover_abajo")
	direccion.y *= 0.75
	velocity = direccion.normalized() * velocidad
	move_and_slide()

	var paso := get_real_velocity()
	if paso.is_zero_approx():
		_cartografo.play("reposo_" + _rumbo)
		return

	if absf(paso.x) > absf(paso.y):
		_rumbo = "este" if paso.x > 0.0 else "oeste"
	else:
		_rumbo = "sur" if paso.y > 0.0 else "norte"
	_cartografo.play("caminar_" + _rumbo)
