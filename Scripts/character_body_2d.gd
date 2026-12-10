extends CharacterBody2D

@export var velocidad: float = 110.0
var ultima_direccion: String = "abajo"

@onready var anim: AnimatedSprite2D = $AnimatedSprite2D

func _physics_process(_delta: float) -> void:
	var direccion: Vector2 = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	
	if direccion != Vector2.ZERO:
		var dir_visual: Vector2 = direccion
		dir_visual.y *= 0.75
		velocity = dir_visual.normalized() * velocidad
		
		# Elige la animación según el eje con mayor movimiento
		if abs(direccion.x) > abs(direccion.y):
			ultima_direccion = "lado"
			anim.flip_h = direccion.x < 0
			anim.play("caminar_lado")
		else:
			anim.flip_h = false
			if direccion.y < 0:
				ultima_direccion = "arriba"
				anim.play("caminar_arriba")
			else:
				ultima_direccion = "abajo"
				anim.play("caminar_abajo")
	else:
		velocity = Vector2.ZERO
		anim.play("idle_" + ultima_direccion)
		
	move_and_slide()
