extends Node2D

## Efecto local en la rejilla del actor, reutilizable para impulso y contacto.
var restante := 0.0
var electrico := false

func iniciar(punto: Vector2, energia: bool) -> void:
	position = punto
	electrico = energia
	restante = 1
	queue_redraw()

func _process(delta: float) -> void:
	if restante > 0:
		restante = maxf(0, restante - delta * 6)
		queue_redraw()

func _draw() -> void:
	if restante <= 0: return
	var radio := 4 + 6 * (1-restante)
	if electrico:
		draw_arc(Vector2.ZERO, radio, -2.7, 0.9, 7, Color("#a8bd98"), 1)
	for i in 5:
		var direccion := Vector2.from_angle(i * TAU / 5)
		var inicio := direccion * radio
		draw_line(inicio, inicio + direccion*3, Color("#f1cb7e"), 1)
