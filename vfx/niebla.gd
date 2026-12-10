extends ColorRect
## Niebla baja (contención, exterior). Ajusta el tamaño del nodo al área; el suelo queda al 83 % de la altura.
## El dibujo va en vfx/niebla.gdshader. Port de «Fog» (Sprite Fusion, MIT).

signal terminado


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	resized.connect(_ajustar)
	_ajustar()


func _ajustar() -> void:
	(material as ShaderMaterial).set_shader_parameter("tamano", size)


## Funde la niebla a cero en 2,5 s, como stop() del original.
func detener() -> void:
	var tw := create_tween()
	tw.tween_property(material, "shader_parameter/nivel", 0.0, 2.5)
	tw.finished.connect(terminado.emit)
