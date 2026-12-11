extends RefCounted

const PASO := 24.0
const MARGEN_CELDA := 32.0
const BUSQUEDA_ORIGEN := 72.0

var _grilla := AStarGrid2D.new()
var _consulta := PhysicsShapeQueryParameters2D.new()


func preparar(area: Rect2, jugador: CharacterBody2D) -> void:
	_grilla.region = Rect2i(Vector2i.ZERO, Vector2i((area.size / PASO).floor()))
	_grilla.cell_size = Vector2.ONE * PASO
	_grilla.offset = area.position + _grilla.cell_size * 0.5
	_grilla.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES
	_grilla.update()

	var espacio := jugador.get_world_2d().direct_space_state
	var caja := RectangleShape2D.new()
	caja.size = Vector2.ONE * MARGEN_CELDA
	_consulta.shape = caja
	_consulta.collision_mask = jugador.collision_mask
	_consulta.exclude = [jugador.get_rid()]
	for y in range(_grilla.region.size.y):
		for x in range(_grilla.region.size.x):
			var celda := Vector2i(x, y)
			_consulta.transform = Transform2D(0.0, _grilla.get_point_position(celda))
			if not espacio.intersect_shape(_consulta, 1).is_empty():
				_grilla.set_point_solid(celda)

	var colision: CollisionShape2D = jugador.get_node("CollisionShape2D")
	_consulta.shape = colision.shape


func calcular(espacio: PhysicsDirectSpaceState2D, origen: Vector2, destino: Vector2, radio_entrada: float) -> PackedVector2Array:
	if _grilla.region.size == Vector2i.ZERO or origen.distance_squared_to(destino) <= radio_entrada * radio_entrada:
		return PackedVector2Array()

	var llegadas := _celdas_cercanas(destino, radio_entrada)
	for salida in _celdas_cercanas(origen, BUSQUEDA_ORIGEN):
		if not _tramo_libre(espacio, origen, _grilla.get_point_position(salida)):
			continue
		for llegada in llegadas:
			var camino := _grilla.get_point_path(salida, llegada)
			if not camino.is_empty():
				return _simplificar(espacio, origen, camino)
	return PackedVector2Array()


func _celdas_cercanas(punto: Vector2, radio: float) -> Array[Vector2i]:
	var celdas: Array[Vector2i] = []
	var centro := Vector2i(((punto - _grilla.offset) / PASO).round())
	var alcance := ceili(radio / PASO)
	for y in range(centro.y - alcance, centro.y + alcance + 1):
		for x in range(centro.x - alcance, centro.x + alcance + 1):
			var celda := Vector2i(x, y)
			if not _grilla.region.has_point(celda) or _grilla.is_point_solid(celda):
				continue
			if punto.distance_squared_to(_grilla.get_point_position(celda)) <= radio * radio:
				celdas.append(celda)
	celdas.sort_custom(func(a: Vector2i, b: Vector2i) -> bool:
		return punto.distance_squared_to(_grilla.get_point_position(a)) < punto.distance_squared_to(_grilla.get_point_position(b))
	)
	return celdas


func _simplificar(espacio: PhysicsDirectSpaceState2D, origen: Vector2, camino: PackedVector2Array) -> PackedVector2Array:
	var ruta := PackedVector2Array([origen])
	var siguiente := 0
	while siguiente < camino.size():
		var partida := ruta[-1]
		while siguiente + 1 < camino.size() and _tramo_libre(espacio, partida, camino[siguiente + 1]):
			siguiente += 1
		ruta.append(camino[siguiente])
		siguiente += 1
	return ruta


func _tramo_libre(espacio: PhysicsDirectSpaceState2D, inicio: Vector2, fin: Vector2) -> bool:
	_consulta.transform = Transform2D(0.0, inicio)
	_consulta.motion = fin - inicio
	return espacio.cast_motion(_consulta)[0] >= 1.0
