extends Control

## Escaparate sonoro independiente de AUD-01 (Fase 1).
## Abrir con F6 en Godot 4.7.2 para audicionar direcciones musicales,
## propuestas de tema principal, identidad acústica SIA/UTOPIA y bocetos.
## No modifica la candidata académica ni las mecánicas existentes.

const CATALOGO_PATH := "res://assets/audio/aud_01/catalogo_fase1.json"

const COLOR_FONDO := Color("#1a2220")
const COLOR_PANEL := Color("#252a25")
const COLOR_BORDE := Color("#646e48")
const COLOR_ARENA := Color("#bba982")
const COLOR_AMBAR := Color("#efc27a")
const COLOR_VERDE := Color("#a1bf82")
const COLOR_ROJO := Color("#b7493d")

@onready var _player_musica: AudioStreamPlayer = %ReproductorMusica
@onready var _player_efecto: AudioStreamPlayer = %ReproductorEfecto

var _entradas: Array = []
var _actual: Dictionary = {}
var _lbl_titulo: Label
var _lbl_meta: Label
var _lbl_tiempo: Label
var _barra_progreso: ProgressBar
var _btn_pausa: Button
var _btn_bucle: CheckButton
var _slider_vol: HSlider
var _bucle_forzado := true


func _ready() -> void:
	_cargar_catalogo()
	_construir_ui()
	_player_musica.finished.connect(_al_terminar_musica)
	if _entradas.size() > 0:
		_seleccionar(_entradas[0], false)


func _cargar_catalogo() -> void:
	if not FileAccess.file_exists(CATALOGO_PATH):
		return
	var archivo := FileAccess.open(CATALOGO_PATH, FileAccess.READ)
	if archivo == null:
		return
	var txt := archivo.get_as_text()
	var parsed: Variant = JSON.parse_string(txt)
	if parsed is Array:
		_entradas = parsed


func _construir_ui() -> void:
	var fondo := ColorRect.new()
	fondo.color = COLOR_FONDO
	fondo.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(fondo)

	var margen := MarginContainer.new()
	margen.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	for lado in [SIDE_LEFT, SIDE_TOP, SIDE_RIGHT, SIDE_BOTTOM]:
		margen.add_theme_constant_override("margin_" + _lado_nombre(lado), 20)
	add_child(margen)

	var raiz := VBoxContainer.new()
	raiz.add_theme_constant_override("separation", 12)
	margen.add_child(raiz)

	var cabecera := HBoxContainer.new()
	cabecera.add_theme_constant_override("separation", 12)
	raiz.add_child(cabecera)

	var titulo := Label.new()
	titulo.text = "MATNICHAN · AUD-01 · Escaparate Sonoro (Fase 1)"
	titulo.add_theme_font_size_override("font_size", 22)
	titulo.modulate = COLOR_AMBAR
	titulo.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	cabecera.add_child(titulo)

	var subtitulo := Label.new()
	subtitulo.text = "Revisión creativa · OGG Vorbis 44.1 kHz · Godot 4.7.2"
	subtitulo.modulate = COLOR_VERDE
	cabecera.add_child(subtitulo)

	var cuerpo := HSplitContainer.new()
	cuerpo.size_flags_vertical = Control.SIZE_EXPAND_FILL
	cuerpo.split_offset = 660
	raiz.add_child(cuerpo)

	var scroll := ScrollContainer.new()
	scroll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	cuerpo.add_child(scroll)

	var lista := VBoxContainer.new()
	lista.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	lista.add_theme_constant_override("separation", 10)
	scroll.add_child(lista)

	var categorias := [
		["direccion_musical", "1. Tres direcciones musicales"],
		["tema_principal", "2. Tres propuestas de Tema Principal (motivo compartido)"],
		["institucion_sia", "3. Identidad acústica · SIA (88.0 / 88.4)"],
		["institucion_utopia", "4. Identidad acústica · UTOPIA (24.0)"],
		["sintonia", "5. Sintonía · Medidor de campo"],
		["boceto_escena", "6. Bocetos de escena (05-audio.md)"],
	]
	for par in categorias:
		var cat_id: String = par[0]
		var cat_titulo: String = par[1]
		var grupo := _entradas.filter(func(e: Dictionary) -> bool: return e.get("categoria", "") == cat_id)
		if grupo.is_empty():
			continue
		var lbl_cat := Label.new()
		lbl_cat.text = cat_titulo
		lbl_cat.add_theme_font_size_override("font_size", 16)
		lbl_cat.modulate = COLOR_AMBAR
		lista.add_child(lbl_cat)

		for entrada in grupo:
			var btn := Button.new()
			var es_efecto := int(entrada.get("canales", 2)) == 1
			var etiqueta_canal := "SFX Mono" if es_efecto else ("Bucle Estéreo" if entrada.get("bucle", false) else "Estéreo")
			btn.text = "%s  [%s · %.2fs]" % [entrada.get("titulo", ""), etiqueta_canal, float(entrada.get("duracion_s", 0.0))]
			btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
			btn.pressed.connect(_seleccionar.bind(entrada, true))
			lista.add_child(btn)

	var panel_der := PanelContainer.new()
	panel_der.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	var estilo := StyleBoxFlat.new()
	estilo.bg_color = COLOR_PANEL
	estilo.border_color = COLOR_BORDE
	estilo.set_border_width_all(2)
	estilo.set_content_margin_all(18)
	panel_der.add_theme_stylebox_override("panel", estilo)
	cuerpo.add_child(panel_der)

	var info_box := VBoxContainer.new()
	info_box.add_theme_constant_override("separation", 12)
	panel_der.add_child(info_box)

	_lbl_titulo = Label.new()
	_lbl_titulo.add_theme_font_size_override("font_size", 19)
	_lbl_titulo.modulate = COLOR_AMBAR
	_lbl_titulo.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	info_box.add_child(_lbl_titulo)

	_lbl_meta = Label.new()
	_lbl_meta.modulate = COLOR_ARENA
	_lbl_meta.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_lbl_meta.size_flags_vertical = Control.SIZE_EXPAND_FILL
	info_box.add_child(_lbl_meta)

	_barra_progreso = ProgressBar.new()
	_barra_progreso.min_value = 0.0
	_barra_progreso.max_value = 1.0
	_barra_progreso.show_percentage = false
	info_box.add_child(_barra_progreso)

	_lbl_tiempo = Label.new()
	_lbl_tiempo.modulate = COLOR_VERDE
	_lbl_tiempo.text = "0.00 s / 0.00 s"
	info_box.add_child(_lbl_tiempo)

	var controles := HBoxContainer.new()
	controles.add_theme_constant_override("separation", 10)
	info_box.add_child(controles)

	var btn_play := Button.new()
	btn_play.text = "Reproducir"
	btn_play.pressed.connect(_reproducir_actual)
	controles.add_child(btn_play)

	_btn_pausa = Button.new()
	_btn_pausa.text = "Pausar"
	_btn_pausa.pressed.connect(_alternar_pausa)
	controles.add_child(_btn_pausa)

	var btn_stop := Button.new()
	btn_stop.text = "Detener todo"
	btn_stop.pressed.connect(_detener_todo)
	controles.add_child(btn_stop)

	_btn_bucle = CheckButton.new()
	_btn_bucle.text = "Repetir bucle"
	_btn_bucle.button_pressed = true
	_btn_bucle.toggled.connect(func(on: bool) -> void: _bucle_forzado = on)
	controles.add_child(_btn_bucle)

	var vol_box := HBoxContainer.new()
	vol_box.add_theme_constant_override("separation", 10)
	info_box.add_child(vol_box)

	var lbl_vol := Label.new()
	lbl_vol.text = "Ganancia (dB):"
	vol_box.add_child(lbl_vol)

	_slider_vol = HSlider.new()
	_slider_vol.min_value = -24.0
	_slider_vol.max_value = 0.0
	_slider_vol.step = 0.5
	_slider_vol.value = -3.0
	_slider_vol.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_slider_vol.value_changed.connect(_al_cambiar_volumen)
	vol_box.add_child(_slider_vol)
	_al_cambiar_volumen(_slider_vol.value)

	var pie := Label.new()
	pie.text = "Consejo de escucha: puedes reproducir un tema o ambiente en bucle y disparar encima las firmas de SIA, UTOPIA o el barrido de Sintonía."
	pie.modulate = COLOR_VERDE
	pie.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	info_box.add_child(pie)


func _lado_nombre(lado: int) -> String:
	match lado:
		SIDE_LEFT:
			return "left"
		SIDE_TOP:
			return "top"
		SIDE_RIGHT:
			return "right"
		_:
			return "bottom"


func _seleccionar(entrada: Dictionary, reproducir: bool) -> void:
	_actual = entrada
	_lbl_titulo.text = str(entrada.get("titulo", ""))

	var qa_wav: Dictionary = entrada.get("qa_wav", {})
	var qa_ogg: Dictionary = entrada.get("qa_ogg", {})
	var salto_txt := ""
	if qa_wav.get("loop_seam_jump_dbfs", null) != null:
		salto_txt = "\nContinuidad de bucle (salto en costura): %s dBFS" % str(qa_wav.get("loop_seam_jump_dbfs"))

	_lbl_meta.text = (
		"ID: %s\n"
		+ "Instrumentación: %s\n"
		+ "Canales: %s · Duración: %.2f s · Bucle: %s\n"
		+ "Maestro WAV: %s (pico %s dBFS, RMS %s dBFS)%s\n"
		+ "OGG Godot: %s (%s B, máx %s dB)\n"
		+ "Herramienta: %s\n"
		+ "Licencia: %s"
	) % [
		str(entrada.get("id", "")),
		str(entrada.get("instrumentacion", "")),
		"Mono" if int(entrada.get("canales", 2)) == 1 else "Estéreo",
		float(entrada.get("duracion_s", 0.0)),
		"Sí" if entrada.get("bucle", false) else "No",
		str(entrada.get("wav_maestro", "")),
		str(qa_wav.get("peak_dbfs", "?")),
		str(qa_wav.get("rms_dbfs", "?")),
		salto_txt,
		str(entrada.get("ogg_godot", "")),
		str(qa_ogg.get("bytes", "?")),
		str(qa_ogg.get("ogg_max_db", "?")),
		str(entrada.get("herramienta", "")),
		str(entrada.get("licencia", "")),
	]

	if reproducir:
		_reproducir_actual()


func _reproducir_actual() -> void:
	if _actual.is_empty():
		return
	var ogg_rel := str(_actual.get("ogg_godot", ""))
	var res_path := "res://" + ogg_rel
	if not ResourceLoader.exists(res_path):
		return
	var stream := load(res_path) as AudioStream
	if stream == null:
		return

	if int(_actual.get("canales", 2)) == 1:
		_player_efecto.stream = stream
		_player_efecto.play()
	else:
		_player_musica.stream = stream
		_player_musica.stream_paused = false
		_player_musica.play()
		_btn_pausa.text = "Pausar"


func _al_terminar_musica() -> void:
	if _bucle_forzado and bool(_actual.get("bucle", false)) and _player_musica.stream != null:
		_player_musica.play()


func _alternar_pausa() -> void:
	if not _player_musica.playing and not _player_musica.stream_paused:
		return
	_player_musica.stream_paused = not _player_musica.stream_paused
	_btn_pausa.text = "Reanudar" if _player_musica.stream_paused else "Pausar"


func _detener_todo() -> void:
	_player_musica.stop()
	_player_efecto.stop()
	_btn_pausa.text = "Pausar"


func _al_cambiar_volumen(db: float) -> void:
	_player_musica.volume_db = db
	_player_efecto.volume_db = db


func _process(_delta: float) -> void:
	if _player_musica.stream != null and (_player_musica.playing or _player_musica.stream_paused):
		var len_s := _player_musica.stream.get_length()
		var pos_s := _player_musica.get_playback_position()
		_barra_progreso.value = clampf(pos_s / maxf(0.01, len_s), 0.0, 1.0)
		_lbl_tiempo.text = "%.2f s / %.2f s" % [pos_s, len_s]
	else:
		_barra_progreso.value = 0.0
		_lbl_tiempo.text = "0.00 s / %.2f s" % float(_actual.get("duracion_s", 0.0))
