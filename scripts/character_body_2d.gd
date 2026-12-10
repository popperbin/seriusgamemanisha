extends CharacterBody2D

@export var velocidad: float = 220.0

func _physics_process(_delta: float) -> void:
	# Lee el joystick izquierdo, la cruceta (D-Pad) y las flechas en 4 direcciones
	var direccion: Vector2 = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")

	if direccion != Vector2.ZERO:
		# Ajuste isométrico sutil (en vista isométrica el eje vertical se percibe un poco más corto)
		direccion.y *= 0.75
		velocity = direccion.normalized() * velocidad

		# Orientar el marcador según el desplazamiento horizontal
		if direccion.x < -0.1:
			$Marcador.scale.x = -1.0
		elif direccion.x > 0.1:
			$Marcador.scale.x = 1.0
	else:
		velocity = Vector2.ZERO

	move_and_slide()
