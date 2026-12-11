extends Camera2D

@export var panoramica: Sprite2D


func _ready() -> void:
	var area := panoramica.global_transform * panoramica.get_rect()
	limit_left = roundi(area.position.x)
	limit_top = roundi(area.position.y)
	limit_right = roundi(area.end.x)
	limit_bottom = roundi(area.end.y)
