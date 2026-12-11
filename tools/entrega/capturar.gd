extends SceneTree
# HISTÓRICO (v0.2): usa scenes/core/flujo.tscn, retirado en INT-04. Las capturas actuales se
# generan con tests/int04_recorrido.tscn y MATNICHAN_CAPTURAS (ver docs/int-04).
# Recorre la v0.2 (cf9ffb7) y guarda una captura de cada pantalla. Copiar a la raíz de ese commit y ejecutar con ventana:
# godot --script res://capturar.gd -- <carpeta-de-destino>

var f
var destino := ""
var registro: Array[String] = []

func _initialize() -> void:
	destino = OS.get_cmdline_user_args()[0]
	correr.call_deferred()

func foto(nombre: String, espera := 0.7) -> void:
	await create_timer(espera).timeout
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png(destino.path_join(nombre + ".png"))
	var barras: Dictionary = f.estado.barras
	registro.append("%s · pantalla=%s · agua=%d comida=%d salud=%d energia=%d" % [nombre, f.pantalla, barras.agua, barras.comida, barras.salud, barras.energia])

func entrar(id: String) -> void:
	f.exterior()
	f.acceso(id)
	await foto("entrada-" + id)
	f.jugar(id)

func correr() -> void:
	f = load("res://scenes/core/flujo.tscn").instantiate()
	root.add_child(f)
	current_scene = f
	await foto("01-menu", 1.5)
	f.ayuda()
	await foto("02-como-jugar")
	f.sonido()
	await foto("03-sonido-creditos")
	f.iniciar()
	await foto("04-intro", 1.2)
	f.exterior()
	await foto("05-exterior", 1.5)

	await entrar("almacen")
	await create_timer(0.8).timeout
	var juego = f.juego
	for carta in juego._cartas:
		if carta.suministro == 1: carta.foco_teclado.pressed.emit()
	await foto("06-almacen")
	for tipo in 6:
		for carta in juego._cartas:
			if carta.suministro == tipo and not f.juego == null: carta.foco_teclado.pressed.emit()
	await foto("07-resultado-almacen", 1.2)
	f.ver_mochila()
	await foto("08-mochila")
	f.exterior()
	await foto("09-exterior-radio")
	f.radio()
	await foto("10-radio")
	f.leer(0)
	await foto("11-transmision")

	await entrar("laboratorio")
	await foto("12-laboratorio", 1.2)
	var prueba = load("res://tests/p0_integracion.gd").new()
	for indice in prueba.solucion_deslizante(f.juego._orden):
		f.juego._casillas[indice].pressed.emit()
	prueba.free()
	await foto("13-resultado-laboratorio", 1.2)

	await entrar("contencion")
	await create_timer(1.0).timeout
	juego = f.juego
	juego._resolver_turno(6, 2, false)
	await foto("14-contencion", 0.9)
	juego._resolver_turno(2, 5, true)
	await create_timer(1.2).timeout
	juego._resolver_turno(5, 1, false)
	await create_timer(1.2).timeout
	juego._resolver_turno(6, 1, false)
	await foto("15-resultado-contencion", 4.0)
	f.exterior()
	await foto("16-exterior-final")
	f.epilogo()
	await foto("17-epilogo-grabacion")
	f.escuchar("E01", 1)
	f.escuchar("E01", 2)
	await foto("18-refugio-07")
	f.victoria()
	await foto("19-victoria", 1.2)

	# Ruta de derrota: perder en Almacén hasta agotar la salud.
	f.iniciar()
	f.exterior()
	var intentos := 0
	while not f.estado.derrota() and intentos < 8:
		f.exterior()
		f.acceso("almacen")
		f.jugar("almacen")
		await create_timer(0.3).timeout
		f.juego._finalizar("derrota")
		intentos += 1
		await create_timer(0.3).timeout
	registro.append("derrotas hasta agotar la salud: %d" % intentos)
	await foto("20-derrota", 1.2)
	f.iniciar()
	f.exterior()
	await foto("21-reinicio")
	var salida := FileAccess.open(destino.path_join("recorrido-capturas.txt"), FileAccess.WRITE)
	salida.store_string("\n".join(registro) + "\n")
	salida.close()
	print("\n".join(registro))
	quit()
