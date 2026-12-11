extends SceneTree

func _initialize() -> void:
	root.add_child.call_deferred(preload("res://tests/int02_runner.gd").new())
