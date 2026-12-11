extends SceneTree

## INT-04 · Recorrido completo de la versión integrada. Preferir
## `godot --headless --fixed-fps 60 res://tests/int04_recorrido.tscn`; este
## lanzador carga el runner cuando los autoloads ya existen.

func _initialize() -> void:
	_montar.call_deferred()


func _montar() -> void:
	root.add_child(load("res://tests/int04_runner.gd").new())
