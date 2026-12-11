extends SceneTree
## Juega el capítulo miles de veces al azar:
## godot --headless --path . -s res://prototipos/capitulo2/probar.gd

const PARTIDAS := 20000

func _init() -> void:
	var juego = load("res://prototipos/capitulo2/capitulo2.gd").new()
	juego.cargar()
	var vistas := {}
	var elegidas := {}
	var textos := {}
	var errores := []
	seed(7)
	for partida in PARTIDAS:
		juego.reiniciar()
		for paso in 100:
			vistas[juego.escena] = true
			for linea in juego.lineas():
				textos[linea[1]] = true
			var opciones: Array = juego.opciones()
			if juego.datos.escenas[juego.escena].opciones.is_empty():
				break
			if opciones.is_empty():
				errores.append("sin salida en %s con %s" % [juego.escena, juego.valores])
				break
			var opcion: Dictionary = opciones.pick_random()
			elegidas["%s → %s" % [juego.escena, opcion.texto]] = true
			juego.elegir(opcion)
			if juego.valores.raciones < 0:
				errores.append("raciones negativas en %s" % juego.escena)
		if juego.escena != "noche":
			errores.append("partida %d no llegó al final (quedó en %s)" % [partida, juego.escena])
		if not errores.is_empty():
			break
	for id in juego.datos.escenas:
		var escena: Dictionary = juego.datos.escenas[id]
		if not vistas.has(id):
			errores.append("escena inalcanzable: " + id)
		for opcion in escena.opciones:
			if not elegidas.has("%s → %s" % [id, opcion.texto]):
				errores.append("opción que nunca aparece: %s → %s" % [id, opcion.texto])
		for l in escena.lineas:
			if not l[0].begins_with("@") and not textos.has(l[1]):
				errores.append("línea que nunca aparece: %s → %s" % [id, l[1]])
	for error in errores:
		printerr("ERROR ", error)
	print("%d escenas, %d partidas, %d errores" % [juego.datos.escenas.size(), PARTIDAS, errores.size()])
	juego.free()
	quit(1 if errores else 0)
