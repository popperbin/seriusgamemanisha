extends Node2D

func _enter_tree() -> void:
	var capas: Array[CanvasLayer] = []
	var cantidad_visibles := 0
	for hijo in get_children():
		if hijo is CanvasLayer:
			capas.append(hijo)
			cantidad_visibles += int(hijo.visible)

	if cantidad_visibles > 1:
		push_warning("Para probar un minijuego, deja visible una sola capa dentro de Minijuegos.")

	for capa in capas:
		var activa := cantidad_visibles == 1 and capa.visible
		capa.visible = activa
		capa.process_mode = Node.PROCESS_MODE_INHERIT if activa else Node.PROCESS_MODE_DISABLED
