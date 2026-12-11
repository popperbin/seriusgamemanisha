extends Control

const CARAS := preload("res://assets/sprites/combate/dado_caras.png")
const TIRADA := preload("res://assets/sprites/combate/dado_tirada.png")

@export var luz := Color("#aac976")
@export_enum("Inclinado", "Recto") var variante := 0

@onready var _sprite: TextureRect = $Sprite
@onready var _rotulo: Label = $Resultado
@onready var _metal := _sprite.material as ShaderMaterial
@onready var _bandeja := $Bandeja.material as ShaderMaterial

var _valor := 0
var _impulso := 0
var _destello: Tween


func _ready() -> void:
	_metal.set_shader_parameter(&"luz", luz)
	_bandeja.set_shader_parameter(&"luz", luz)
	_rotulo.add_theme_color_override(&"font_color", luz.lightened(0.22))
	restaurar()


func iniciar_tirada() -> void:
	_apagar_destello()
	_sprite.texture = TIRADA
	_metal.set_shader_parameter(&"cuadricula", Vector2(2, 5))
	_metal.set_shader_parameter(&"intensidad", 1.0)
	_rotulo.text = "—"
	animar_tirada(0.0)


func animar_tirada(progreso: float) -> void:
	var fotograma := (mini(int(progreso * 10.0), 9) + variante * 2) % 10
	_metal.set_shader_parameter(&"celda", Vector2(fotograma % 2, floori(fotograma / 2.0)))
	var lado := -1.0 if variante == 0 else 1.0
	var recorrido := lado * 54.0 * pow(1.0 - progreso, 2.0)
	var rebote := -28.0 * absf(sin(progreso * TAU * 1.2)) * (1.0 - progreso)
	_metal.set_shader_parameter(&"desplazamiento", Vector2(recorrido, rebote))
	_bandeja.set_shader_parameter(&"impacto", 0.12 + 0.18 * absf(sin(progreso * TAU * 2.0)))


func mostrar_resultado(valor: int, impulso := 0) -> void:
	_valor = valor
	_impulso = impulso
	restaurar()
	if valor == 0:
		return

	_metal.set_shader_parameter(&"barrido", 0.0)
	_bandeja.set_shader_parameter(&"impacto", 0.85)
	_destello = create_tween().set_parallel()
	_destello.tween_property(_metal, "shader_parameter/barrido", 1.0, 0.48)
	_destello.tween_property(_bandeja, "shader_parameter/impacto", 0.0, 0.42)


func restaurar() -> void:
	_apagar_destello()
	_sprite.texture = CARAS
	_metal.set_shader_parameter(&"celda", Vector2(variante, maxi(_valor - 1, 0)))
	_metal.set_shader_parameter(&"cuadricula", Vector2(2, 6))
	_metal.set_shader_parameter(&"desplazamiento", Vector2.ZERO)
	_metal.set_shader_parameter(&"intensidad", 0.42 if _valor == 0 else 1.0)
	if _valor == 0:
		_rotulo.text = "—"
	elif _impulso > 0:
		_rotulo.text = "%d + %d" % [_valor, _impulso]
	else:
		_rotulo.text = str(_valor)


func _apagar_destello() -> void:
	if _destello != null:
		_destello.kill()
		_destello = null
	_metal.set_shader_parameter(&"barrido", 1.0)
	_bandeja.set_shader_parameter(&"impacto", 0.0)
