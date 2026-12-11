extends Control

## Escaparate integral AUD-02 (F6 en Godot 4.7.2).
## Reúne la biblioteca completa (14 pistas de AUD-01 + 37 de AUD-02),
## prueba transiciones contextuales por buses y simula las secuencias de
## sincronía de ART-ENM-02 (Confinado) y ART-UI-01 (Cartógrafo y Sintonía).

const CAT_AUD01 := "res://assets/audio/aud_01/catalogo_fase1.json"
const CAT_AUD02 := "res://assets/audio/aud_02/catalogo_fase2.json"
const ORQUESTADOR_SCRIPT := preload("res://assets/audio/aud_02/orquestador_aud02.gd")

const COLOR_FONDO := Color("#18201e")
const COLOR_PANEL := Color("#252a25")
const COLOR_BORDE := Color("#646e48")
const COLOR_AMBAR := Color("#efc27a")
const COLOR_VERDE := Color("#a1bf82")
const COLOR_ARENA := Color("#bba982")

var _orq: Node
var _catalogo: Array = []
var _lbl_estado: Label
var _lbl_detalle: Label
var _tween_sim: Tween
var _timer_paso: Timer
var _caminando := false
var _superficie := "earth"
var _cuadro_paso := 0
var _player_individual: AudioStreamPlayer


func _ready() -> void:
	_orq = ORQUESTADOR_SCRIPT.new()
	add_child(_orq)
	_player_individual = AudioStreamPlayer.new()
	_player_individual.bus = &"Master"
	add_child(_player_individual)

	_timer_paso = Timer.new()
	_timer_paso.wait_time = 0.125  # 125 ms por cuadro del Cartógrafo (6 cuadros = 750 ms)
	_timer_paso.timeout.connect(_al_tick_paso)
	add_child(_timer_paso)

	_cargar_catalogos()
	_construir_ui()


func _cargar_catalogos() -> void:
	for ruta in [CAT_AUD01, CAT_AUD02]:
		if not FileAccess.file_exists(ruta):
			continue
		var f := FileAccess.open(ruta, FileAccess.READ)
		if f == null:
			continue
		var parsed: Variant = JSON.parse_string(f.get_as_text())
		if parsed is Array:
			for item in parsed:
				_catalogo.append(item)


func _construir_ui() -> void:
	var bg := ColorRect.new()
	bg.color = COLOR_FONDO
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(bg)

	var m := MarginContainer.new()
	m.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	for side in ["margin_left", "margin_top", "margin_right", "margin_bottom"]:
		m.add_theme_constant_override(side, 16)
	add_child(m)

	var root_box := VBoxContainer.new()
	root_box.add_theme_constant_override("separation", 10)
	m.add_child(root_box)

	var hdr := HBoxContainer.new()
	root_box.add_child(hdr)
	var tit := Label.new()
	tit.text = "MATNICHAN · AUD-02 · Biblioteca contextual y sincronía audiovisual (51 recursos)"
	tit.add_theme_font_size_override("font_size", 20)
	tit.modulate = COLOR_AMBAR
	tit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	hdr.add_child(tit)

	var btn_stop := Button.new()
	btn_stop.text = "Silenciar todo"
	btn_stop.pressed.connect(_detener_todo)
	hdr.add_child(btn_stop)

	_lbl_estado = Label.new()
	_lbl_estado.text = "Estado: listo · Buses activos (Master, Musica, Ambiente, SFX, UI, Sintonia)"
	_lbl_estado.modulate = COLOR_VERDE
	root_box.add_child(_lbl_estado)

	var split := HSplitContainer.new()
	split.size_flags_vertical = Control.SIZE_EXPAND_FILL
	split.split_offset = 650
	root_box.add_child(split)

	# Panel izquierdo: biblioteca completa (51 pistas)
	var scroll := ScrollContainer.new()
	scroll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	split.add_child(scroll)

	var lista := VBoxContainer.new()
	lista.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	lista.add_theme_constant_override("separation", 6)
	scroll.add_child(lista)

	var grupos := [
		["musica_contextual", "AUD-02 · Música contextual y variaciones de «Última Señal»"],
		["ambiente_escenario", "AUD-02 · Ambientes por escenario"],
		["transicion", "AUD-02 · Transiciones entre exterior e interiores"],
		["combate_confinado", "AUD-02 · Combate y El Confinado (ART-ENM-02)"],
		["pasos_cartografo", "AUD-02 · Pasos del Cartógrafo (ART-UI-01 · 0/375 ms)"],
		["ui_sintonia", "AUD-02 · Interfaz y frecuencias de Sintonía"],
		["direccion_musical", "AUD-01 (conservado) · Tres direcciones musicales"],
		["tema_principal", "AUD-01 (conservado) · Tres propuestas de Tema Principal"],
		["institucion_sia", "AUD-01 (aprobado) · Identidad SIA"],
		["institucion_utopia", "AUD-01 (aprobado) · Identidad UTOPIA"],
		["sintonia", "AUD-01 (aprobado) · Barrido Sintonía"],
		["boceto_escena", "AUD-01 (aprobado) · Bocetos de escena"],
	]
	for g in grupos:
		var items := _catalogo.filter(func(e: Dictionary) -> bool: return e.get("categoria", "") == g[0])
		if items.is_empty():
			continue
		var lbl := Label.new()
		lbl.text = g[1]
		lbl.modulate = COLOR_AMBAR
		lbl.add_theme_font_size_override("font_size", 15)
		lista.add_child(lbl)
		for it in items:
			var b := Button.new()
			b.text = "%s [%.2fs · %s]" % [str(it.get("titulo", "")), float(it.get("duracion_s", 0.0)), "Mono" if int(it.get("canales", 2)) == 1 else "Estéreo"]
			b.alignment = HORIZONTAL_ALIGNMENT_LEFT
			b.pressed.connect(_audicionar_pista.bind(it))
			lista.add_child(b)

	# Panel derecho: pruebas contextuales y de sincronía
	var panel_der := PanelContainer.new()
	panel_der.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	var st := StyleBoxFlat.new()
	st.bg_color = COLOR_PANEL
	st.border_color = COLOR_BORDE
	st.set_border_width_all(2)
	st.set_content_margin_all(14)
	panel_der.add_theme_stylebox_override("panel", st)
	split.add_child(panel_der)

	var der := VBoxContainer.new()
	der.add_theme_constant_override("separation", 8)
	panel_der.add_child(der)

	var sec1 := Label.new()
	sec1.text = "1. Transiciones contextuales (Musica + Ambiente)"
	sec1.modulate = COLOR_AMBAR
	der.add_child(sec1)

	var grid_esc := GridContainer.new()
	grid_esc.columns = 3
	der.add_child(grid_esc)
	for par in [
		["Menú (rota P3/P1/P2)", "menu", false],
		["Intro", "intro", false],
		["Exterior", "exterior", true],
		["Almacén", "almacen", true],
		["Laboratorio", "laboratorio", true],
		["Contención Pre", "contencion_pre", true],
		["Combate Confinado", "contencion_combate", false],
		["Mochila / Ing.", "mochila", false],
		["Victoria", "victoria", false],
		["Derrota", "derrota", false],
		["Epílogo Silencio", "epilogo_silencio", false],
		["Refugio 07", "refugio_07", false],
	]:
		var btn_e := Button.new()
		btn_e.text = par[0]
		btn_e.pressed.connect(_probar_contexto.bind(par[1], par[2]))
		grid_esc.add_child(btn_e)

	var sec2 := Label.new()
	sec2.text = "2. Simulador ART-ENM-02 (marca_audio con tiempos reales)"
	sec2.modulate = COLOR_AMBAR
	der.add_child(sec2)

	var grid_enm := GridContainer.new()
	grid_enm.columns = 2
	der.add_child(grid_enm)
	for seq in [
		["Impulso + Ataque (+65 ms contacto)", "impulso_ataque"],
		["Preparación + Ataque (+65 ms)", "prep_ataque"],
		["Daño al Confinado (0 ms)", "dano"],
		["Defensa / Empate (0 ms)", "defensa"],
		["Derrota jefe (+360 ms aro_suelo)", "derrota_jefe"],
		["Victoria jefe (0 ms)", "victoria_jefe"],
		["Retirada Ingeniero (0 ms)", "retirada"],
		["Cancelar secuencia (nueva tirada)", "cancelar"],
	]:
		var btn_s := Button.new()
		btn_s.text = seq[0]
		btn_s.pressed.connect(_simular_combate.bind(seq[1]))
		grid_enm.add_child(btn_s)

	var sec3 := Label.new()
	sec3.text = "3. Simulador ART-UI-01 (Cartógrafo 0/375 ms y Sintonía)"
	sec3.modulate = COLOR_AMBAR
	der.add_child(sec3)

	var row_ui := HBoxContainer.new()
	der.add_child(row_ui)
	var btn_walk := Button.new()
	btn_walk.text = "Caminar (alternar)"
	btn_walk.pressed.connect(func() -> void:
		_caminando = not _caminando
		_cuadro_paso = 0
		if _caminando:
			_timer_paso.start()
		else:
			_timer_paso.stop()
		_lbl_estado.text = "Marcha Cartógrafo: %s (%s)" % ["ACTIVA" if _caminando else "DETENIDA", _superficie]
	)
	row_ui.add_child(btn_walk)

	var btn_surf := Button.new()
	btn_surf.text = "Superficie: Tierra/Hormigón"
	btn_surf.pressed.connect(func() -> void:
		_superficie = "concrete" if _superficie == "earth" else "earth"
		_lbl_estado.text = "Superficie pasos: " + _superficie
	)
	row_ui.add_child(btn_surf)

	var btn_rad := Button.new()
	btn_rad.text = "Gesto Radio (0/400 ms)"
	btn_rad.pressed.connect(_simular_gesto_radio)
	row_ui.add_child(btn_rad)

	var grid_sin := GridContainer.new()
	grid_sin.columns = 4
	der.add_child(grid_sin)
	for f in [
		["Aviso radio", &"aviso"],
		["Dial SON-03", &"barrido"],
		["88.0 SIA", &"sia_880"],
		["88.4 Local", &"sia_884"],
		["24.0 UTOPIA", &"utopia_240"],
		["55.5 Emerg.", &"emergencia_555"],
		["--.- Desc.", &"desconocida"],
		["07.0 Refugio", &"refugio_07"],
	]:
		var b_sin := Button.new()
		b_sin.text = f[0]
		b_sin.pressed.connect(func() -> void:
			_orq.reproducir_sintonia(f[1])
			_lbl_estado.text = "Sintonía emitida: " + String(f[1])
		)
		grid_sin.add_child(b_sin)

	_lbl_detalle = Label.new()
	_lbl_detalle.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_lbl_detalle.modulate = COLOR_ARENA
	_lbl_detalle.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_lbl_detalle.text = "Selecciona cualquier pista o simulador de sincronía para inspeccionar bus, niveles QA y origen."
	der.add_child(_lbl_detalle)


func _audicionar_pista(item: Dictionary) -> void:
	var ruta := "res://" + str(item.get("ogg_godot", ""))
	if not ResourceLoader.exists(ruta):
		return
	var stream := load(ruta) as AudioStream
	if stream == null:
		return
	_player_individual.bus = StringName(str(item.get("bus", "Master")))
	if AudioServer.get_bus_index(_player_individual.bus) == -1:
		_player_individual.bus = &"Master"
	_player_individual.stream = stream
	_player_individual.play()
	var qa: Dictionary = item.get("qa_wav", {})
	_lbl_estado.text = "Reproduciendo [%s] en bus %s" % [str(item.get("id", "")), str(_player_individual.bus)]
	_lbl_detalle.text = (
		"Título: %s\nInstrumentación: %s\nDuración: %.2f s · Bucle: %s · Canales: %s\n"
		+ "Pico WAV: %s dBFS · RMS: %s dBFS\nLicencia: %s"
	) % [
		str(item.get("titulo", "")),
		str(item.get("instrumentacion", "")),
		float(item.get("duracion_s", 0.0)),
		"Sí" if item.get("bucle", false) else "No",
		"Mono" if int(item.get("canales", 2)) == 1 else "Estéreo",
		str(qa.get("peak_dbfs", "?")),
		str(qa.get("rms_dbfs", "?")),
		str(item.get("licencia", "")),
	]


func _probar_contexto(escena: String, con_transicion: bool) -> void:
	_player_individual.stop()
	_orq.cambiar_contexto(escena, 0.85, con_transicion)
	_lbl_estado.text = "Contexto activo: %s (crossfade 0.85 s)" % escena


func _simular_combate(modo: String) -> void:
	if _tween_sim:
		_tween_sim.kill()
	if modo == "cancelar":
		_orq.cancelar_combate()
		_lbl_estado.text = "Combate cancelado (nueva tirada / reinicio)"
		return
	_tween_sim = create_tween()
	match modo:
		"impulso_ataque":
			_orq.al_marca_combate(&"impulso", 0)
			_tween_sim.tween_interval(0.225)
			_tween_sim.tween_callback(_orq.al_marca_combate.bind(&"preparacion", 0))
			_tween_sim.tween_interval(0.270)
			_tween_sim.tween_callback(_orq.al_marca_combate.bind(&"ataque", 0))
			_tween_sim.tween_interval(0.065)
			_tween_sim.tween_callback(_orq.al_marca_combate.bind(&"contacto", 1))
		"prep_ataque":
			_orq.al_marca_combate(&"preparacion", 0)
			_tween_sim.tween_interval(0.270)
			_tween_sim.tween_callback(_orq.al_marca_combate.bind(&"ataque", 0))
			_tween_sim.tween_interval(0.065)
			_tween_sim.tween_callback(_orq.al_marca_combate.bind(&"contacto", 1))
		"dano":
			_orq.al_marca_combate(&"dano", 0)
		"defensa":
			_orq.al_marca_combate(&"defensa", 0)
		"derrota_jefe":
			_orq.al_marca_combate(&"derrota", 0)
			_tween_sim.tween_interval(0.360)
			_tween_sim.tween_callback(_orq.al_marca_combate.bind(&"aro_suelo", 3))
		"victoria_jefe":
			_orq.al_marca_combate(&"victoria", 0)
		"retirada":
			_orq.al_marca_combate(&"retirada", 0)
	_lbl_estado.text = "Simulación ART-ENM-02: " + modo


func _simular_gesto_radio() -> void:
	if _tween_sim:
		_tween_sim.kill()
	_orq.al_cuadro_cartografo(&"radio", 0, false, _superficie)
	_tween_sim = create_tween()
	_tween_sim.tween_interval(0.400)
	_tween_sim.tween_callback(_orq.reproducir_sintonia.bind(&"barrido"))
	_lbl_estado.text = "Gesto Radio: alzar @ 0 ms -> barrido @ 400 ms"


func _al_tick_paso() -> void:
	_orq.al_cuadro_cartografo(&"caminar_este", _cuadro_paso, _caminando, _superficie)
	_cuadro_paso = (_cuadro_paso + 1) % 6


func _detener_todo() -> void:
	if _tween_sim:
		_tween_sim.kill()
	_caminando = false
	_timer_paso.stop()
	_player_individual.stop()
	_orq.detener_musica(0.2)
	_orq.detener_ambiente(0.2)
	_orq.cancelar_combate()
	_lbl_estado.text = "Todo detenido"
