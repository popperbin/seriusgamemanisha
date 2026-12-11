extends Control

@export var terreno: Node2D
@export var jugador: Node2D

@onready var _marcador: Control = $MarcadorJugador

var _piezas: Array[Sprite2D] = []
var _limites: Rect2
var _proyeccion := Transform2D.IDENTITY
var _area_visible: Rect2


func _ready() -> void:
	for hijo in terreno.get_children():
		var pieza := hijo as Sprite2D
		if pieza == null or pieza.texture == null:
			continue
		var area := pieza.transform * pieza.get_rect()
		_limites = area if _piezas.is_empty() else _limites.merge(area)
		_piezas.append(pieza)

	resized.connect(_encuadrar)
	_encuadrar()


func _encuadrar() -> void:
	if _piezas.is_empty():
		return

	var escala := minf(size.x / _limites.size.x, size.y / _limites.size.y)
	var origen := size * 0.5 - _limites.get_center() * escala
	_proyeccion = Transform2D(Vector2(escala, 0), Vector2(0, escala), origen)
	_area_visible = _proyeccion * _limites
	queue_redraw()


func _draw() -> void:
	for pieza in _piezas:
		var area := _proyeccion * (pieza.transform * pieza.get_rect())
		draw_texture_rect(pieza.texture, area, false)


func _process(_delta: float) -> void:
	if _area_visible.size.x <= _marcador.size.x or _area_visible.size.y <= _marcador.size.y:
		return

	var mitad := _marcador.size * 0.5
	var posicion := _proyeccion * terreno.to_local(jugador.global_position)
	_marcador.position = posicion.clamp(_area_visible.position + mitad, _area_visible.end - mitad) - mitad
