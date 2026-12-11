extends Control

var frecuencia := ""

func _draw() -> void:
	var borde := Color("#ae9f7d")
	draw_line(Vector2(0,15), Vector2(size.x,15), borde)
	for i in 41:
		var x := (size.x-1)*i/40
		draw_line(Vector2(x, 2 if i%5 == 0 else 9), Vector2(x,18), borde)
	if frecuencia.is_valid_float():
		var x := clampf(float(frecuencia)/108.0,0,1)*(size.x-4)
		draw_rect(Rect2(x,0,4,22),Color("#eda75d"))
