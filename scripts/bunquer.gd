extends Area2D

const COLOR_DISTANTE := Color("#d8c394")
const COLOR_ACCESO := Color("#a3e2bb")
const COLOR_BLOQUEO := Color("#efb37e")
const BORDE_MARCA := [Vector2(0, -20), Vector2(9, -11), Vector2(0, -2), Vector2(-9, -11)]
const LUZ_MARCA := [Vector2(0, -16), Vector2(5, -11), Vector2(0, -6), Vector2(-5, -11)]

@export var titulo: String
@export var codigo: String
@export var objetivo: String
@export var accion := "Abrir compuerta"
@export var vista: Texture2D
@export var minijuego: PackedScene
@export var requiere_tarjeta := false

@export_group("Señal de victoria", "senal_")
@export var senal_emisor: String
@export_multiline var senal_mensaje: String
@export_multiline var senal_pista: String
@export var senal_voz: AudioStream

@onready var _etiqueta: Label = $Placa/Etiqueta

var _color_entrada := COLOR_DISTANTE


func _ready() -> void:
	_etiqueta.text = titulo
	resaltar_entrada(false)


func radio_entrada() -> float:
	var zona: CollisionShape2D = $ZonaEntrada
	var circulo := zona.shape as CircleShape2D
	return circulo.radius * minf(absf(zona.global_scale.x), absf(zona.global_scale.y))


func resaltar_entrada(cerca: bool, acceso_permitido := true) -> void:
	_color_entrada = COLOR_DISTANTE
	if cerca:
		_color_entrada = COLOR_ACCESO if acceso_permitido else COLOR_BLOQUEO
	_etiqueta.add_theme_color_override(&"font_color", _color_entrada)
	queue_redraw()


func _draw() -> void:
	draw_colored_polygon(PackedVector2Array(BORDE_MARCA), Color("#111c19"))
	draw_colored_polygon(PackedVector2Array(LUZ_MARCA), _color_entrada)
