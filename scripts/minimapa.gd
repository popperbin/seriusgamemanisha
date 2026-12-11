extends Control

const Bunquer := preload("res://scripts/bunquer.gd")
const RutaMinimapa := preload("res://scripts/ruta_minimapa.gd")
const COLOR_RUTA := Color("#8ce7ff")
const COLOR_BORDE_RUTA := Color("#13242b")
const ALTO_OBJETIVO := 27.0
const DISTANCIA_RECALCULO := 18.0
const INTERVALO_RECALCULO := 0.12

@export var terreno: Node2D
@export var jugador: CharacterBody2D

@onready var _marcador: Control = $MarcadorJugador
@onready var _leyenda: Label = $Objetivo

var _piezas: Array[Sprite2D] = []
var _limites: Rect2
var _proyeccion := Transform2D.IDENTITY
var _area_visible: Rect2
var _destino: Bunquer
var _navegacion: RutaMinimapa
var _ruta := PackedVector2Array()
var _origen_ruta: Vector2
var _recalcular := false
var _espera := 0.0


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
	set_physics_process(false)


func fijar_objetivo(destino: Bunquer) -> void:
	if destino == _destino:
		return
	_destino = destino
	_leyenda.visible = destino != null
	_leyenda.text = "Destino  ·  %s" % destino.titulo if destino != null else ""
	_ruta.clear()
	_recalcular = true
	_encuadrar()
	set_physics_process(destino != null)


func _encuadrar() -> void:
	if _piezas.is_empty():
		return

	var area_mapa := size
	if _leyenda.visible:
		area_mapa.y -= ALTO_OBJETIVO
	var escala := minf(area_mapa.x / _limites.size.x, area_mapa.y / _limites.size.y)
	var origen := area_mapa * 0.5 - _limites.get_center() * escala
	_proyeccion = Transform2D(Vector2(escala, 0), Vector2(0, escala), origen)
	_area_visible = _proyeccion * _limites
	queue_redraw()


func _draw() -> void:
	for pieza in _piezas:
		var area := _proyeccion * (pieza.transform * pieza.get_rect())
		draw_texture_rect(pieza.texture, area, false)

	if _destino == null:
		return
	if _ruta.size() >= 2:
		var puntos := PackedVector2Array()
		for punto in _ruta:
			puntos.append(_proyeccion * terreno.to_local(punto))
		draw_polyline(puntos, COLOR_BORDE_RUTA, 5.5, true)
		draw_polyline(puntos, COLOR_RUTA, 2.5, true)

	var centro := _proyeccion * terreno.to_local(_destino.global_position)
	centro = centro.clamp(_area_visible.position + Vector2(8, 8), _area_visible.end - Vector2(8, 8))
	draw_circle(centro, 8.0, COLOR_BORDE_RUTA, true, -1.0, true)
	draw_circle(centro, 5.5, COLOR_RUTA, false, 2.0, true)
	draw_circle(centro, 2.0, COLOR_RUTA, true, -1.0, true)


func _physics_process(delta: float) -> void:
	if not is_visible_in_tree() or _piezas.is_empty():
		return
	_espera -= delta
	var origen := jugador.global_position
	if not _recalcular and (_espera > 0.0 or _origen_ruta.distance_squared_to(origen) < DISTANCIA_RECALCULO * DISTANCIA_RECALCULO):
		return
	if _navegacion == null:
		_navegacion = RutaMinimapa.new()
		_navegacion.preparar(terreno.global_transform * _limites, jugador)

	var espacio := jugador.get_world_2d().direct_space_state
	_ruta = _navegacion.calcular(espacio, origen, _destino.global_position, _destino.radio_entrada())
	_origen_ruta = origen
	_recalcular = false
	_espera = INTERVALO_RECALCULO
	queue_redraw()


func _process(_delta: float) -> void:
	if _area_visible.size.x <= _marcador.size.x or _area_visible.size.y <= _marcador.size.y:
		return

	var mitad := _marcador.size * 0.5
	var posicion := _proyeccion * terreno.to_local(jugador.global_position)
	_marcador.position = posicion.clamp(_area_visible.position + mitad, _area_visible.end - mitad) - mitad
