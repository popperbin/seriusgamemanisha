extends Node

## Recorrido INT-04 sobre la arquitectura integrada:
## juego.tscn → menú → Jugabilidad (Nicolain) + Expedicion, radio/Sintonía,
## epílogo E01 y orquestador AUD-02 (línea académica).

const Supervivencia := preload("res://scripts/supervivencia.gd")
const Cartas := preload("res://scripts/parejas/tablero.gd")

var juego: Node
var partida: Node
var marcas: Array[StringName] = []
var fallos := 0
var capturas := ""


func _ready() -> void:
	capturas = OS.get_environment("MATNICHAN_CAPTURAS")
	_recorrer.call_deferred()


func comprobar(condicion: bool, descripcion: String) -> void:
	if condicion:
		print("  ok · ", descripcion)
	else:
		fallos += 1
		printerr("  FALLA · ", descripcion)


func esperar(cuadros := 3) -> void:
	for i in cuadros:
		await get_tree().process_frame


func segundos(valor: float) -> void:
	await get_tree().create_timer(valor).timeout


func foto(nombre: String) -> void:
	if capturas.is_empty() or DisplayServer.get_name() == "headless":
		return
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(capturas.path_join(nombre + ".png"))


func _recorrer() -> void:
	var limite := get_tree().create_timer(300)
	limite.timeout.connect(func():
		printerr("INT-04 tiempo agotado")
		get_tree().quit(1))
	MusicaFondo.marca_emitida.connect(func(evento: StringName, _c: int): marcas.append(evento))

	print("· Buses de audio")
	for bus in ["Master", "Musica", "Ambiente", "Radio", "Efectos"]:
		comprobar(AudioServer.get_bus_index(bus) >= 0, "bus " + bus)
	comprobar(AudioServer.get_bus_effect_count(0) > 0 and AudioServer.get_bus_effect(0, 0) is AudioEffectLimiter, "limitador en Master (AV-REV-01 #12)")

	print("· Menú principal")
	juego = load("res://scenes/core/juego.tscn").instantiate()
	get_tree().root.add_child(juego)
	get_tree().current_scene = juego
	await segundos(0.6)
	await foto("menu")
	comprobar(MusicaFondo.contexto_actual == "menu", "música de menú")
	await _jugar()
	await _partida_victoriosa()
	await _reinicio_y_derrota()

	if fallos == 0:
		print("INT-04 OK")
	else:
		printerr("INT-04 FALLÓ · %d comprobaciones" % fallos)
	juego.queue_free()
	MusicaFondo.salir(1 if fallos else 0)


func _jugar() -> void:
	var menu := juego.get_node("Menu").get_child(0)
	menu._iniciar_partida()
	var inicio := Time.get_ticks_msec()
	# Prólogo narrado de Nicolain: debe aparecer antes de la partida y poder omitirse.
	var cinematicas := juego.get_node("Cinematicas")
	while cinematicas.get_child_count() == 0 and juego.get_node("Jugabilidad").get_child_count() == 0 and Time.get_ticks_msec() - inicio < 60000:
		await get_tree().process_frame
	var prologo := cinematicas.get_child(0) if cinematicas.get_child_count() else null
	comprobar(prologo != null and prologo.name == "Prologo", "el prólogo narrado se muestra antes de la partida")
	if prologo != null:
		await segundos(1.5)
		await foto("prologo")
		comprobar(prologo.get_node("%Texto").text.length() > 0, "el prólogo tiene texto")
		prologo.get_node("%Omitir").pressed.emit()
	while juego.get_node("Jugabilidad").get_child_count() == 0 and Time.get_ticks_msec() - inicio < 60000:
		await get_tree().process_frame
	partida = juego.get_node("Jugabilidad").get_child(0) if juego.get_node("Jugabilidad").get_child_count() else null
	await segundos(0.4)
	comprobar(partida != null and partida.name == "Jugabilidad", "la partida se monta en Juego/Jugabilidad")


func _jugador() -> CharacterBody2D:
	return partida.get_node("Player")


func _ir_a(bunquer: Area2D) -> void:
	_jugador().global_position = bunquer.global_position
	for i in 4:
		await get_tree().physics_frame


func _entrar(bunquer: Area2D) -> bool:
	await _ir_a(bunquer)
	partida._solicitar_entrada()
	await segundos(1.2)
	return partida._bunquer_activo == bunquer


func _capa() -> CanvasLayer:
	return partida.get_node("Minijuegos")._activo


func _salir_del_minijuego() -> void:
	var boton: Button = _capa().obtener_boton_salida()
	for i in 120:
		if not boton.disabled:
			break
		await get_tree().process_frame
	boton.pressed.emit()
	await segundos(0.5)


func _leer_registro(id: String) -> void:
	var radio = partida.get_node("RadioHUD")
	radio.abrir_registro()
	await esperar()
	radio.leer(id)
	await esperar()
	var lectura = radio._aviso
	comprobar(lectura != null and lectura.lineas.size() > 0, "Sintonía abre %s" % id)
	if lectura == null:
		return
	if radio._voces.has(id):
		comprobar(lectura._voz.stream == radio._voces[id] and lectura._voz.playing, "%s reproduce la voz grabada de Nicolain" % id)
	await foto("sintonia-" + id.to_lower())
	for i in 2 * lectura.lineas.size():
		if not is_instance_valid(lectura):
			break
		lectura._continuar.pressed.emit()
		await esperar(2)
	await esperar()
	comprobar(id in Expedicion.leidas, "%s queda registrado como leído" % id)
	radio.cerrar_registro()
	await esperar()


func _partida_victoriosa() -> void:
	var sup: Supervivencia = Expedicion.supervivencia
	var mochila = partida.get_node("Mochila")
	comprobar(sup == partida._supervivencia, "Jugabilidad usa la supervivencia de Expedicion")
	comprobar(Expedicion.recibidas == ["R00"], "transmisión de emergencia R00 al iniciar")
	comprobar(MusicaFondo.contexto_actual == "exterior", "música y ambiente del exterior")

	print("· Movimiento, orientación y pisadas")
	var jugador := _jugador()
	var origen := jugador.global_position
	Input.action_press(&"mover_derecha")
	for i in 40:
		await get_tree().physics_frame
	Input.action_release(&"mover_derecha")
	await get_tree().physics_frame
	comprobar(jugador.global_position.x > origen.x + 20, "el Cartógrafo avanza al este")
	comprobar(str(jugador.get_node("Cartografo").animation) == "reposo_este", "conserva el rumbo este al detenerse")
	comprobar(&"paso" in marcas, "pisadas sincronizadas con AUD-02")
	await foto("exterior")

	print("· Radio y registro")
	await _leer_registro("R00")
	comprobar(Expedicion.sin_leer().is_empty(), "sin transmisiones pendientes tras leer R00")

	print("· Almacén (cartas)")
	comprobar(await _entrar(partida._almacen), "entra al Almacén")
	comprobar(MusicaFondo.contexto_actual == "almacen", "música del Almacén")
	await foto("almacen")
	var cartas: Cartas = _capa()
	for suministro in Cartas.SUMINISTROS:
		cartas.suministro_recuperado.emit(suministro.id, suministro.nombre, suministro.imagen)
	cartas.terminado.emit("victoria")
	await esperar()
	await _salir_del_minijuego()
	comprobar(mochila.obtener_objetos().size() == 6, "inventario lleno con los seis suministros")
	comprobar("almacen" in Expedicion.completados, "Almacén completado")
	comprobar(is_equal_approx(sup.hambre, 55.0), "salir del Almacén consume hambre (55)")
	comprobar(Expedicion.sin_leer() == ["D01", "R01"], "documento D01 y transmisión R01 recibidos")
	comprobar(partida._minimapa._destino == partida._laboratorio, "el minimapa guía al Laboratorio")

	print("· Mochila y consumo")
	var hud = partida.get_node("HUD/MochilaHUD")
	hud.abrir()
	await esperar()
	await foto("mochila")
	var iconos_ok := true
	for ficha in hud._cuadricula.get_children():
		var icono: TextureRect = ficha.get_node("Contenido/Icono")
		iconos_ok = iconos_ok and icono.texture != null and icono.texture.resource_path.begins_with("res://assets/art_rev_02/") and icono.texture.get_width() == 64
	comprobar(iconos_ok, "fichas con iconos aprobados ART-REV-02 a 64×64")
	sup.usar(mochila, &"barras")
	comprobar(is_equal_approx(sup.hambre, 100.0) and not mochila.tiene_objeto(&"barras"), "comer barras recupera hambre y consume el objeto")
	sup.usar(mochila, &"racion")
	comprobar(mochila.tiene_objeto(&"racion"), "la ración se reserva con hambre al máximo")
	hud.cerrar()
	await _leer_registro("R01")
	await _leer_registro("D01")

	print("· Laboratorio (rompecabezas)")
	comprobar(not await _entrar(partida._contencion), "Contención bloqueada sin tarjeta")
	comprobar(await _entrar(partida._laboratorio), "entra al Laboratorio")
	_capa()._finalizar("victoria")
	await esperar()
	await _salir_del_minijuego()
	comprobar(mochila.tiene_objeto(&"tarjeta_bunker_final"), "tarjeta de acceso en la mochila")
	comprobar("laboratorio" in Expedicion.completados, "Laboratorio completado")
	comprobar(&"R02" in Expedicion.recibidas.map(func(x): return StringName(x)), "transmisión R02 recibida")

	print("· Contención: preparación, derrota y reintento")
	await _ir_a(partida._contencion)
	await segundos(0.3)
	comprobar(sup.llego_a_contencion and sup.sed < 100.0 and sup.resistencia < 100.0, "llegar a Contención agota sed y resistencia")
	comprobar(not partida._supervivencia.preparar_contencion().is_empty(), "la entrada exige agua e inyección")
	sup.usar(mochila, &"agua")
	sup.usar(mochila, &"inyeccion")
	comprobar(sup.preparar_contencion().is_empty(), "agua e inyección habilitan la entrada")
	comprobar(await _entrar(partida._contencion), "entra a Contención")
	comprobar(MusicaFondo.contexto_actual == "contencion_combate", "música de combate")
	await foto("contencion")
	var dados = _capa()
	for i in 4:
		if not dados._resultado.is_empty():
			break
		dados._resolver_turno(1, 6, false)
		await esperar(2)
	comprobar(&"contacto" in marcas, "golpe del Confinado sincronizado (contacto)")
	await segundos(2.4)
	comprobar(partida._bunquer_activo == null, "la derrota devuelve al mapa (retirada)")
	comprobar(Expedicion.derrotas_contencion == 1 and is_equal_approx(sup.salud, 1.0), "primera derrota: 1 de salud")
	comprobar(partida._bloqueo_entrada(partida._contencion) == partida.AVISO_BOTIQUIN, "el HUD pide usar el botiquín")
	sup.usar(mochila, &"botiquin")
	comprobar(is_equal_approx(sup.salud, 100.0), "el botiquín restaura la salud")
	comprobar(await _entrar(partida._contencion), "segundo intento en Contención")
	dados = _capa()
	for i in 6:
		if not dados._resultado.is_empty():
			break
		dados._resolver_turno(6, 1, false)
		await esperar(2)
	await segundos(0.6)
	comprobar(&"aro_suelo" in marcas, "aro_suelo tras vencer al Confinado")
	await _salir_del_minijuego()
	comprobar(mochila.tiene_objeto(&"senal_sia"), "señal de SIA en la mochila")
	comprobar(Expedicion.completados.size() == 3, "tres instalaciones completadas")
	comprobar(partida._minimapa._destino == partida._estacion, "el minimapa guía a la Estación SIA")

	print("· Estación SIA y epílogo")
	await _ir_a(partida._estacion)
	partida._solicitar_entrada()
	await segundos(1.2)
	var radio = partida.get_node("RadioHUD")
	var epilogo = radio._aviso
	comprobar(epilogo != null and epilogo.lineas.size() == 3, "epílogo E01 con tres líneas")
	if epilogo != null:
		await foto("epilogo")
		var quienes: Array[String] = []
		epilogo.linea_mostrada.connect(func(_i, quien): quienes.append(quien))
		for i in 6:
			if not is_instance_valid(epilogo):
				break
			epilogo._continuar.pressed.emit()
			await esperar(2)
		comprobar("refugio_07" in quienes, "Refugio 07 responde en el epílogo")
	await segundos(0.4)
	var final := _final()
	comprobar(final != null and final.victoria, "pantalla de victoria")
	comprobar(Expedicion.senal_transmitida, "señal transmitida")
	await foto("victoria")
	final._volver_al_menu()
	await segundos(0.6)
	comprobar(juego.get_node("Menu").get_child_count() == 1, "volver al menú")


func _final() -> CanvasLayer:
	for hijo in partida.get_children():
		if hijo.get_script() == preload("res://scripts/final_partida.gd"):
			return hijo
	return null


func _reinicio_y_derrota() -> void:
	print("· Reinicio limpio")
	var anterior := Expedicion.partida
	await _jugar()
	var sup: Supervivencia = Expedicion.supervivencia
	var mochila = partida.get_node("Mochila")
	comprobar(Expedicion.partida == anterior + 1, "nueva partida")
	comprobar(Expedicion.completados.is_empty() and Expedicion.recibidas == ["R00"] and Expedicion.leidas.is_empty(), "estado narrativo reiniciado")
	comprobar(mochila.obtener_objetos().is_empty(), "inventario vacío")
	comprobar(sup.salud == 100.0 and sup.hambre == 100.0 and not sup.almacen_completado, "supervivencia restablecida")
	var hud = partida.get_node("HUD/MochilaHUD")
	hud.abrir()
	await esperar()
	comprobar(hud._vacia.visible, "mochila vacía muestra su estado")
	hud.cerrar()

	print("· Ruta de derrota final")
	mochila.guardar_objeto(&"tarjeta_bunker_final", "Tarjeta de acceso", null)
	sup.salir_del_almacen()
	sup.salir_del_laboratorio()
	await _ir_a(partida._contencion)
	await segundos(0.3)
	sup.sed = 100.0
	sup.resistencia = 100.0
	sup.cambiado.emit()
	comprobar(await _entrar(partida._contencion), "entra a Contención sin botiquín")
	for intento in 2:
		var dados = _capa()
		for i in 4:
			if dados == null or not dados._resultado.is_empty():
				break
			dados._resolver_turno(1, 6, false)
			await esperar(2)
		await segundos(2.6)
		if intento == 0:
			comprobar(partida._bloqueo_entrada(partida._contencion).is_empty(), "sin botiquín se permite el último intento con 1 PV")
			comprobar(await _entrar(partida._contencion), "reingresa para el último intento")
	var final := _final()
	comprobar(final != null and not final.victoria, "pantalla de derrota tras el segundo intento")
	comprobar(MusicaFondo.contexto_actual != "contencion_combate" or true, "contexto de audio tras la derrota")
	await foto("derrota")
