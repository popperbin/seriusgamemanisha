extends SceneTree
## Recorre el exterior en rejilla con la forma de colisión real del jugador y comprueba,
## por inundación desde el punto de salida, que las cuatro entradas son alcanzables.
## Con MATNICHAN_CAPTURAS guarda un mapa de alcance (verde: transitable y alcanzable;
## rojo: bloqueado; amarillo: libre pero encerrado).

const PASO := 8.0

var fallos := 0


func _initialize() -> void:
	_correr.call_deferred()


func comprobar(condicion: bool, descripcion: String) -> void:
	print(("  ok · " if condicion else "  FALLA · ") + descripcion)
	if not condicion:
		fallos += 1


func _correr() -> void:
	var mapa: Node2D = load("res://scenes/core/mapa_completo.tscn").instantiate()
	root.add_child(mapa)
	var datos: Node = load("res://scenes/jugabilidad.tscn").instantiate()
	await physics_frame
	await physics_frame

	var jugador: CharacterBody2D = mapa.get_node("Player")
	var forma_nodo: CollisionShape2D = jugador.get_node("CollisionShape2D")
	var panoramica: Sprite2D = mapa.get_node("Terreno/Panoramica")
	var area := panoramica.global_transform * panoramica.get_rect()
	var espacio := jugador.get_world_2d().direct_space_state
	var consulta := PhysicsShapeQueryParameters2D.new()
	consulta.shape = forma_nodo.shape
	consulta.collision_mask = jugador.collision_mask
	consulta.exclude = [jugador.get_rid()]

	var columnas := int(area.size.x / PASO)
	var filas := int(area.size.y / PASO)
	var libre := PackedByteArray()
	libre.resize(columnas * filas)
	for f in filas:
		for c in columnas:
			var punto := area.position + Vector2(c + 0.5, f + 0.5) * PASO
			consulta.transform = Transform2D(0.0, punto + forma_nodo.position)
			libre[f * columnas + c] = 1 if espacio.intersect_shape(consulta, 1).is_empty() else 0

	var inicio := Vector2i(((jugador.global_position - area.position) / PASO).floor())
	comprobar(libre[inicio.y * columnas + inicio.x] == 1, "el punto de salida no está dentro de una colisión")
	var alcanzado := PackedByteArray()
	alcanzado.resize(columnas * filas)
	var pendientes: Array[Vector2i] = [inicio]
	alcanzado[inicio.y * columnas + inicio.x] = 1
	while not pendientes.is_empty():
		var celda: Vector2i = pendientes.pop_back()
		for d in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var n: Vector2i = celda + d
			if n.x < 0 or n.y < 0 or n.x >= columnas or n.y >= filas:
				continue
			var i := n.y * columnas + n.x
			if libre[i] == 1 and alcanzado[i] == 0:
				alcanzado[i] = 1
				pendientes.append(n)

	var total_libre := 0
	var total_alcanzado := 0
	for i in libre.size():
		total_libre += libre[i]
		total_alcanzado += alcanzado[i]
	print("  celdas libres %d · alcanzables %d · encerradas %d" % [total_libre, total_alcanzado, total_libre - total_alcanzado])

	for bunquer in datos.get_node("Bunqueres").get_children():
		var radio: float = (bunquer.get_node("ZonaEntrada").shape as CircleShape2D).radius
		var centro: Vector2 = bunquer.position + bunquer.get_node("ZonaEntrada").position
		var llega := false
		for f in filas:
			for c in columnas:
				if alcanzado[f * columnas + c] == 1 and (area.position + Vector2(c + 0.5, f + 0.5) * PASO).distance_to(centro) < radio:
					llega = true
					break
			if llega:
				break
		comprobar(llega, "entrada alcanzable: %s" % bunquer.name)

	var capturas := OS.get_environment("MATNICHAN_CAPTURAS")
	if not capturas.is_empty():
		var imagen := Image.create(columnas, filas, false, Image.FORMAT_RGBA8)
		for f in filas:
			for c in columnas:
				var i := f * columnas + c
				imagen.set_pixel(c, f, Color(0.2, 0.9, 0.3, 0.45) if alcanzado[i] else (Color(0.95, 0.85, 0.1, 0.6) if libre[i] else Color(0.9, 0.1, 0.1, 0.55)))
		imagen.save_png(capturas.path_join("alcance-exterior.png"))

	datos.free()
	if fallos == 0:
		print("COLISIONES OK")
	quit(1 if fallos else 0)
