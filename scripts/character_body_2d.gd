extends CharacterBody2D

@export var velocidad: float = 220.0

var direccion_visual := Vector2.ZERO

func _physics_process(_delta: float) -> void:
	# Lee el joystick izquierdo, la cruceta (D-Pad) y las flechas en 4 direcciones
	var direccion: Vector2 = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")

	direccion_visual = direccion
	if direccion != Vector2.ZERO:
		# Ajuste isométrico sutil (en vista isométrica el eje vertical se percibe un poco más corto)
		direccion.y *= 0.75
		velocity = direccion.normalized() * velocidad

	else:
		velocity = Vector2.ZERO

	move_and_slide()
