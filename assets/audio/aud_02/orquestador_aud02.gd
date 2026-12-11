extends Node

## Orquestador contextual y de sincronización audiovisual para MATNICHAN (AUD-02 / INT-02).
##
## Diseñado para conectarse desde INT-02 sin alterar ni duplicar los sonidos
## existentes de Nicolain (dado.ogg, impacto_golpe.ogg, impacto_metal.ogg, acierto.ogg, derrota.ogg).
## Conserva e integra las 14 pistas de AUD-01 junto con las 37 pistas de AUD-02.

const BUS_LAYOUT := preload("res://assets/audio/aud_02/buses_matnichan.tres")

const RUTAS_MUSICA := {
	"menu_p1": "res://assets/audio/aud_01/ogg/tema_principal_p1_camara.ogg",
	"menu_p2": "res://assets/audio/aud_01/ogg/tema_principal_p2_analogico.ogg",
	"menu_p3": "res://assets/audio/aud_01/ogg/tema_principal_p3_sintesis.ogg",
	"dir_a": "res://assets/audio/aud_01/ogg/dir_A_jrpg_acustico.ogg",
	"dir_b": "res://assets/audio/aud_01/ogg/dir_B_retrofuturismo_industrial.ogg",
	"dir_c": "res://assets/audio/aud_01/ogg/dir_C_ambiental_melancolico.ogg",
	"intro": "res://assets/audio/aud_01/ogg/intro_llamada_boceto.ogg",
	"exterior": "res://assets/audio/aud_02/ogg/aud02_mus_exterior_exploracion.ogg",
	"ingeniero": "res://assets/audio/aud_02/ogg/aud02_mus_ingeniero_motivo.ogg",
	"almacen": "res://assets/audio/aud_02/ogg/aud02_mus_almacen_pulso.ogg",
	"laboratorio": "res://assets/audio/aud_02/ogg/aud02_mus_laboratorio_pulso.ogg",
	"contencion_combate": "res://assets/audio/aud_02/ogg/aud02_mus_combate_confinado.ogg",
	"victoria": "res://assets/audio/aud_02/ogg/aud02_mus_victoria_estacion.ogg",
	"derrota": "res://assets/audio/aud_02/ogg/aud02_mus_derrota_expedicion.ogg",
	"epilogo_silencio": "res://assets/audio/aud_02/ogg/aud02_mus_epilogo_silencio.ogg",
	"refugio_07": "res://assets/audio/aud_02/ogg/aud02_mus_refugio07_respuesta.ogg",
}

const RUTAS_AMBIENTE := {
	"exterior": "res://assets/audio/aud_02/ogg/aud02_amb_exterior_viento.ogg",
	"almacen": "res://assets/audio/aud_02/ogg/aud02_amb_almacen.ogg",
	"laboratorio": "res://assets/audio/aud_02/ogg/aud02_amb_laboratorio.ogg",
	"contencion": "res://assets/audio/aud_01/ogg/contencion_ambiente_boceto.ogg",
	"sia_espera": "res://assets/audio/aud_01/ogg/sia_espera_bucle.ogg",
	"utopia_espera": "res://assets/audio/aud_01/ogg/utopia_espera_bucle.ogg",
}

const RUTAS_SFX := {
	"impulso": "res://assets/audio/aud_02/ogg/aud02_sfx_combate_impulso.ogg",
	"preparacion": "res://assets/audio/aud_02/ogg/aud02_sfx_confinado_preparacion.ogg",
	"contacto": "res://assets/audio/aud_02/ogg/aud02_sfx_confinado_contacto.ogg",
	"dano": "res://assets/audio/aud_02/ogg/aud02_sfx_confinado_dano.ogg",
	"defensa": "res://assets/audio/aud_02/ogg/aud02_sfx_combate_empate.ogg",
	"aro_suelo": "res://assets/audio/aud_02/ogg/aud02_sfx_confinado_aro_suelo.ogg",
	"victoria": "res://assets/audio/aud_02/ogg/aud02_sfx_confinado_victoria_alza.ogg",
	"retirada": "res://assets/audio/aud_02/ogg/aud02_sfx_combate_retirada.ogg",
	"paso_tierra_a": "res://assets/audio/aud_02/ogg/aud02_sfx_paso_tierra_a.ogg",
	"paso_tierra_b": "res://assets/audio/aud_02/ogg/aud02_sfx_paso_tierra_b.ogg",
	"paso_hormigon_a": "res://assets/audio/aud_02/ogg/aud02_sfx_paso_hormigon_a.ogg",
	"paso_hormigon_b": "res://assets/audio/aud_02/ogg/aud02_sfx_paso_hormigon_b.ogg",
	"medidor_alzar": "res://assets/audio/aud_02/ogg/aud02_sfx_medidor_alzar.ogg",
	"interaccion": "res://assets/audio/aud_02/ogg/aud02_sfx_interaccion_roce.ogg",
	"entrada_bunker": "res://assets/audio/aud_02/ogg/aud02_trans_entrada_bunker.ogg",
	"salida_exterior": "res://assets/audio/aud_02/ogg/aud02_trans_salida_exterior.ogg",
}

const RUTAS_UI := {
	"foco": "res://assets/audio/aud_02/ogg/aud02_ui_foco.ogg",
	"confirmar": "res://assets/audio/aud_02/ogg/aud02_ui_confirmar.ogg",
	"mochila_abrir": "res://assets/audio/aud_02/ogg/aud02_ui_mochila_abrir.ogg",
	"mochila_cerrar": "res://assets/audio/aud_02/ogg/aud02_ui_mochila_cerrar.ogg",
	"documento": "res://assets/audio/aud_02/ogg/aud02_ui_documento_papel.ogg",
}

const RUTAS_SINTONIA := {
	"aviso": "res://assets/audio/aud_02/ogg/aud02_ui_radio_aviso.ogg",
	"barrido": "res://assets/audio/aud_01/ogg/sintonia_barrido_son03.ogg",
	"sia_880": "res://assets/audio/aud_01/ogg/sia_firma_son02.ogg",
	"sia_884": "res://assets/audio/aud_01/ogg/sia_modulo_degradado.ogg",
	"utopia_240": "res://assets/audio/aud_01/ogg/utopia_firma.ogg",
	"emergencia_555": "res://assets/audio/aud_02/ogg/aud02_sfx_emergencia_555.ogg",
	"desconocida": "res://assets/audio/aud_02/ogg/aud02_sfx_estatica_fuerte.ogg",
	"refugio_07": "res://assets/audio/aud_02/ogg/aud02_sfx_refugio07_onda.ogg",
}

@export var sobrescribir_bus_layout := true

var _musica_a: AudioStreamPlayer
var _musica_b: AudioStreamPlayer
var _musica_activa := 0
var _ambiente_a: AudioStreamPlayer
var _ambiente_b: AudioStreamPlayer
var _ambiente_activo := 0
var _sfx_combate: AudioStreamPlayer
var _sfx_pasos: AudioStreamPlayer
var _ui_player: AudioStreamPlayer
var _sintonia_player: AudioStreamPlayer

var _tween_musica: Tween
var _tween_ambiente: Tween
var _paso_par := false
var _superficie_actual := "earth"
var _musica_actual_id := ""
var _ambiente_actual_id := ""
var _variantes_menu := ["menu_p3", "menu_p1", "menu_p2"]
var _idx_menu := 0


func _ready() -> void:
	if sobrescribir_bus_layout and AudioServer.get_bus_index(&"Efectos") == -1:
		aplicar_layout_buses()
	_musica_a = _crear_player("MusicaA", &"Musica", &"Master")
	_musica_b = _crear_player("MusicaB", &"Musica", &"Master")
	_ambiente_a = _crear_player("AmbienteA", &"Ambiente", &"Master")
	_ambiente_b = _crear_player("AmbienteB", &"Ambiente", &"Master")
	_sfx_combate = _crear_player("SfxCombate", &"SFX", &"Efectos")
	_sfx_pasos = _crear_player("SfxPasos", &"SFX", &"Efectos")
	_ui_player = _crear_player("UiPlayer", &"UI", &"Efectos")
	_sintonia_player = _crear_player("SintoniaPlayer", &"Sintonia", &"Radio")


func _exit_tree() -> void:
	if _tween_musica:
		_tween_musica.kill()
		_tween_musica = null
	if _tween_ambiente:
		_tween_ambiente.kill()
		_tween_ambiente = null
	for p in [_musica_a, _musica_b, _ambiente_a, _ambiente_b, _sfx_combate, _sfx_pasos, _ui_player, _sintonia_player]:
		if is_instance_valid(p):
			p.stop()
			p.stream = null


func aplicar_layout_buses() -> void:
	if BUS_LAYOUT != null:
		AudioServer.set_bus_layout(BUS_LAYOUT)


func _crear_player(nombre: String, bus: StringName, respaldo: StringName) -> AudioStreamPlayer:
	var p := AudioStreamPlayer.new()
	p.name = nombre
	if AudioServer.get_bus_index(bus) != -1:
		p.bus = bus
	elif AudioServer.get_bus_index(respaldo) != -1:
		p.bus = respaldo
	else:
		p.bus = &"Master"
	add_child(p)
	return p


## Conecta directamente con `flujo.audio` (scripts/audio_partida.gd de INT-02).
func conectar_audio_partida(audio_partida: Node) -> void:
	if audio_partida != null and audio_partida.has_signal("marca"):
		if not audio_partida.marca.is_connected(al_marca_int02):
			audio_partida.marca.connect(al_marca_int02)


func al_marca_int02(evento: StringName, cuadro: int) -> void:
	match evento:
		&"exterior":
			_superficie_actual = "earth"
		&"almacen", &"laboratorio", &"contencion":
			_superficie_actual = "concrete"
		&"paso":
			_paso_par = not _paso_par
			var clave := ("paso_tierra_a" if _paso_par else "paso_tierra_b") if _superficie_actual == "earth" else ("paso_hormigon_a" if _paso_par else "paso_hormigon_b")
			reproducir_sfx_en(_sfx_pasos, StringName(clave))
		&"impulso", &"preparacion", &"contacto", &"dano", &"defensa", &"aro_suelo", &"victoria", &"retirada":
			al_marca_combate(evento, cuadro)
		&"radio":
			if cuadro == 0:
				reproducir_sfx_en(_sfx_pasos, &"medidor_alzar")
		&"interaccion":
			if cuadro == 2:
				reproducir_sfx_en(_sfx_pasos, &"interaccion")
		_:
			pass


func cambiar_contexto(escena: String, fundido_s: float = 0.85, reproducir_transicion: bool = false) -> void:
	match escena:
		"menu":
			var clave_menu: String = _variantes_menu[_idx_menu % _variantes_menu.size()]
			_idx_menu += 1
			reproducir_musica(clave_menu, fundido_s)
			detener_ambiente(fundido_s)
		"intro":
			reproducir_musica("intro", 0.4)
			detener_ambiente(0.4)
		"exterior":
			if reproducir_transicion:
				reproducir_sfx(&"salida_exterior")
			reproducir_musica("exterior", fundido_s)
			reproducir_ambiente("exterior", fundido_s)
		"almacen":
			if reproducir_transicion:
				reproducir_sfx(&"entrada_bunker")
			reproducir_musica("almacen", fundido_s)
			reproducir_ambiente("almacen", fundido_s)
		"laboratorio":
			if reproducir_transicion:
				reproducir_sfx(&"entrada_bunker")
			reproducir_musica("laboratorio", fundido_s)
			reproducir_ambiente("laboratorio", fundido_s)
		"contencion_pre":
			if reproducir_transicion:
				reproducir_sfx(&"entrada_bunker")
			reproducir_musica("dir_c", fundido_s)
			reproducir_ambiente("contencion", fundido_s)
		"contencion_combate":
			reproducir_musica("contencion_combate", 0.45)
			reproducir_ambiente("contencion", 0.45)
		"mochila", "personajes":
			reproducir_musica("ingeniero", fundido_s)
		"victoria":
			reproducir_musica("victoria", 0.4)
			detener_ambiente(0.6)
		"derrota":
			reproducir_musica("derrota", 0.25)
			detener_ambiente(0.5)
		"epilogo_silencio":
			reproducir_musica("epilogo_silencio", 0.35)
			detener_ambiente(0.35)
		"refugio_07":
			reproducir_musica("refugio_07", 0.8)
			detener_ambiente(0.8)


func reproducir_musica(id_pista: String, fundido_s: float = 0.8) -> void:
	if id_pista == _musica_actual_id:
		return
	var ruta := str(RUTAS_MUSICA.get(id_pista, ""))
	if ruta == "" or not ResourceLoader.exists(ruta):
		return
	var stream := load(ruta) as AudioStream
	if stream == null:
		return
	_musica_actual_id = id_pista
	var entrante := _musica_b if _musica_activa == 0 else _musica_a
	var saliente := _musica_a if _musica_activa == 0 else _musica_b
	_musica_activa = 1 - _musica_activa
	_hacer_crossfade(entrante, saliente, stream, fundido_s, true)


func reproducir_ambiente(id_amb: String, fundido_s: float = 0.8) -> void:
	if id_amb == _ambiente_actual_id:
		return
	var ruta := str(RUTAS_AMBIENTE.get(id_amb, ""))
	if ruta == "" or not ResourceLoader.exists(ruta):
		return
	var stream := load(ruta) as AudioStream
	if stream == null:
		return
	_ambiente_actual_id = id_amb
	var entrante := _ambiente_b if _ambiente_activo == 0 else _ambiente_a
	var saliente := _ambiente_a if _ambiente_activo == 0 else _ambiente_b
	_ambiente_activo = 1 - _ambiente_activo
	_hacer_crossfade(entrante, saliente, stream, fundido_s, false)


func detener_musica(fundido_s: float = 0.5) -> void:
	_musica_actual_id = ""
	if _tween_musica:
		_tween_musica.kill()
	_tween_musica = create_tween()
	for p in [_musica_a, _musica_b]:
		if p.playing:
			_tween_musica.parallel().tween_property(p, "volume_db", -60.0, fundido_s)
	_tween_musica.tween_callback(func() -> void:
		_musica_a.stop()
		_musica_b.stop()
	)


func detener_ambiente(fundido_s: float = 0.5) -> void:
	_ambiente_actual_id = ""
	if _tween_ambiente:
		_tween_ambiente.kill()
	_tween_ambiente = create_tween()
	for p in [_ambiente_a, _ambiente_b]:
		if p.playing:
			_tween_ambiente.parallel().tween_property(p, "volume_db", -60.0, fundido_s)
	_tween_ambiente.tween_callback(func() -> void:
		_ambiente_a.stop()
		_ambiente_b.stop()
	)


func _hacer_crossfade(entrante: AudioStreamPlayer, saliente: AudioStreamPlayer, stream: AudioStream, dur: float, es_musica: bool) -> void:
	var tw := create_tween()
	if es_musica:
		if _tween_musica:
			_tween_musica.kill()
		_tween_musica = tw
	else:
		if _tween_ambiente:
			_tween_ambiente.kill()
		_tween_ambiente = tw

	entrante.stream = stream
	entrante.volume_db = -48.0
	entrante.play()
	tw.parallel().tween_property(entrante, "volume_db", 0.0, maxf(0.05, dur))
	if saliente.playing:
		tw.parallel().tween_property(saliente, "volume_db", -60.0, maxf(0.05, dur))
		tw.tween_callback(saliente.stop)


## Contrato directo para ART-ENM-02 (`Interfaz/EscenaActores.marca_audio`).
## No reproduce nada en `reposo` ni `ataque` (el contacto llega a +65 ms en `contacto`)
## y cancela el sonido previo si empieza un nuevo turno, retirada o reinicio.
func al_marca_combate(evento: StringName, _cuadro: int = 0) -> void:
	match evento:
		&"impulso", &"preparacion", &"contacto", &"dano", &"defensa", &"aro_suelo", &"victoria", &"retirada":
			_sfx_combate.stop()
			reproducir_sfx_en(_sfx_combate, evento)
		_:
			pass


func cancelar_combate() -> void:
	_sfx_combate.stop()


## Contrato directo para ART-UI-01 (`Cartografo.frame_changed`).
func al_cuadro_cartografo(animacion: StringName, cuadro: int, en_movimiento: bool, superficie: String = "earth") -> void:
	var anim_str := String(animacion)
	if anim_str.begins_with("caminar"):
		if en_movimiento and (cuadro == 0 or cuadro == 3):
			_paso_par = not _paso_par
			var clave := ("paso_tierra_a" if _paso_par else "paso_tierra_b") if superficie == "earth" else ("paso_hormigon_a" if _paso_par else "paso_hormigon_b")
			reproducir_sfx_en(_sfx_pasos, StringName(clave))
	elif animacion == &"radio" and cuadro == 0:
		reproducir_sfx_en(_sfx_pasos, &"medidor_alzar")
	elif animacion == &"interaccion" and cuadro == 2:
		reproducir_sfx_en(_sfx_pasos, &"interaccion")


func reproducir_sfx(id_sfx: StringName) -> void:
	reproducir_sfx_en(_sfx_combate, id_sfx)


func reproducir_sfx_en(player: AudioStreamPlayer, id_sfx: StringName) -> void:
	var ruta := str(RUTAS_SFX.get(String(id_sfx), ""))
	if ruta == "" or not ResourceLoader.exists(ruta):
		return
	var stream := load(ruta) as AudioStream
	if stream:
		player.stream = stream
		player.play()


func reproducir_ui(id_ui: StringName) -> void:
	var ruta := str(RUTAS_UI.get(String(id_ui), ""))
	if ruta == "" or not ResourceLoader.exists(ruta):
		return
	var stream := load(ruta) as AudioStream
	if stream:
		_ui_player.stream = stream
		_ui_player.play()


func reproducir_sintonia(id_senial: StringName) -> void:
	var ruta := str(RUTAS_SINTONIA.get(String(id_senial), ""))
	if ruta == "" or not ResourceLoader.exists(ruta):
		return
	var stream := load(ruta) as AudioStream
	if stream:
		_sintonia_player.stop()
		_sintonia_player.stream = stream
		_sintonia_player.play()
