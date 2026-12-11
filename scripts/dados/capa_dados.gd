extends CanvasLayer

## Los actores pueden reaccionar a la tirada y al daño sin volver a calcularlos.
signal turno_resuelto(dado_jugador: int, dado_enemigo: int, impulso: int, dano_jugador: int, dano_enemigo: int)
signal terminado(resultado: String)

const DadoVisual := preload("res://scripts/dados/dado_visual.gd")
const ActorContencion := preload("res://scripts/dados/actor_contencion.gd")
const SONIDO_GOLPE := preload("res://assets/audio/juego/impacto_golpe.ogg")
const SONIDO_METAL := preload("res://assets/audio/juego/impacto_metal.ogg")
const SONIDO_VICTORIA := preload("res://assets/audio/juego/acierto.ogg")
const SONIDO_DERROTA := preload("res://assets/audio/juego/derrota.ogg")
const CARAS_DADO := 6
const DURACION_TIRADA := 0.68
const COSTE_IMPULSO := 5
const BONO_IMPULSO := 1
const COLOR_NEUTRO := Color("#c0c3ad")
const COLOR_ACIERTO := Color("#c5d9a2")
const COLOR_DANO := Color("#f5a594")
const COLOR_IMPACTO := Color("#dd563b")

@export_range(1, 9) var vida_inicial := 3
## El mapa puede asignar la energía disponible antes de añadir la escena al árbol.
@export_range(0, 100) var energia_inicial := 60

var salud_inicial := 1.0

@onready var _interfaz: Control = $Interfaz
@onready var _particulas: CPUParticles2D = %ParticulasContencion
@onready var _impacto_jugador: ColorRect = %ImpactoJugador
@onready var _impacto_enemigo: ColorRect = %ImpactoEnemigo
@onready var _sonido_tirada: AudioStreamPlayer = %SonidoTirada
@onready var _sonido_resultado: AudioStreamPlayer = %SonidoResultado
@onready var _ronda: Label = %Ronda
@onready var _vida_jugador: ProgressBar = %VidaJugador
@onready var _vida_enemigo: ProgressBar = %VidaEnemigo
@onready var _texto_vida_jugador: Label = %PVJugador
@onready var _texto_vida_enemigo: Label = %PVEnemigo
@onready var _dado_jugador: DadoVisual = %DadoJugador
@onready var _dado_enemigo: DadoVisual = %DadoEnemigo
@onready var _actor_jugador: ActorContencion = %ActorJugador
@onready var _actor_enemigo: ActorContencion = %ActorEnemigo
@onready var _energia: Label = %Energia
@onready var _mensaje: Label = %Mensaje
@onready var _tirada_normal: Button = %TiradaNormal
@onready var _tirada_impulsada: Button = %TiradaImpulsada
@onready var _salir: Button = %Salir
@onready var _reiniciar: Button = %Reiniciar
@onready var _volumen_resultado_db := _sonido_resultado.volume_db

var _numero_ronda := 0
var _pv_jugador := 0
var _pv_enemigo := 0
var _energia_gastada := 0
var _resultado := ""
var _animacion_tirada: Tween
var _pulso_impacto: Tween


func _ready() -> void:
	if process_mode == Node.PROCESS_MODE_DISABLED:
		return

	_interfaz.resized.connect(_ajustar_particulas)
	_ajustar_particulas()
	_tirada_impulsada.text = "Impulsar (+%d · −%d energía)" % [BONO_IMPULSO, COSTE_IMPULSO]
	_iniciar_combate()
	MusicaFondo.instalacion("contencion")
	_distinguir_prueba_local.call_deferred()


func obtener_energia_gastada() -> int:
	return _energia_gastada


func obtener_fraccion_salud() -> float:
	return float(_pv_jugador) / vida_inicial


func configurar_prueba_local(activa: bool) -> void:
	_reiniciar.visible = activa


func obtener_boton_salida() -> Button:
	return _salir


func mostrar_retirada() -> void:
	_mensaje.text = "Te retiras de Contención con 1 de salud."
	_ronda.text = "RETIRADA"


func _distinguir_prueba_local() -> void:
	configurar_prueba_local(get_tree().current_scene == self)


func _iniciar_combate() -> void:
	_detener_efectos()
	_numero_ronda = 0
	_energia_gastada = 0
	_resultado = ""
	_pv_jugador = clampi(roundi(salud_inicial * vida_inicial), 1, vida_inicial)
	_pv_enemigo = vida_inicial
	_vida_jugador.max_value = vida_inicial
	_vida_enemigo.max_value = vida_inicial
	_dado_jugador.mostrar_resultado(0)
	_dado_enemigo.mostrar_resultado(0)
	_actor_jugador.reiniciar()
	_actor_enemigo.reiniciar()
	_mostrar_estado("El Confinado bloquea el paso. Tira para iniciar el combate.", COLOR_NEUTRO)
	_tirada_normal.grab_focus()


func _tirar(usar_energia: bool) -> void:
	if not _resultado.is_empty() or (_animacion_tirada and _animacion_tirada.is_running()):
		return
	if usar_energia and _energia_disponible() < COSTE_IMPULSO:
		return

	var jugador := randi_range(1, CARAS_DADO)
	var enemigo := randi_range(1, CARAS_DADO)
	_tirada_normal.disabled = true
	_tirada_impulsada.disabled = true
	_mensaje.text = "Tirando los dados…"
	_mensaje.add_theme_color_override(&"font_color", COLOR_NEUTRO)
	_dado_jugador.iniciar_tirada()
	_dado_enemigo.iniciar_tirada()
	_actor_jugador.preparar_tirada()
	_actor_enemigo.preparar_tirada(usar_energia)
	_sonido_tirada.play()
	if usar_energia:
		MusicaFondo.marca(&"impulso", 0)
	MusicaFondo.marca(&"preparacion", 0)
	_animacion_tirada = create_tween()
	_animacion_tirada.tween_method(_animar_dados, 0.0, 1.0, DURACION_TIRADA)
	_animacion_tirada.tween_callback(_resolver_turno.bind(jugador, enemigo, usar_energia))


func _animar_dados(progreso: float) -> void:
	_dado_jugador.animar_tirada(progreso)
	_dado_enemigo.animar_tirada(progreso)


func _resolver_turno(dado_jugador: int, dado_enemigo: int, usar_energia: bool) -> void:
	if not _resultado.is_empty() or (usar_energia and _energia_disponible() < COSTE_IMPULSO):
		return

	var impulso := BONO_IMPULSO if usar_energia else 0
	if usar_energia:
		_energia_gastada += COSTE_IMPULSO

	_numero_ronda += 1
	var diferencia := dado_jugador + impulso - dado_enemigo
	var dano_jugador := int(diferencia < 0)
	var dano_enemigo := int(diferencia > 0)
	_pv_jugador -= dano_jugador
	_pv_enemigo -= dano_enemigo
	_dado_jugador.mostrar_resultado(dado_jugador, impulso)
	_dado_enemigo.mostrar_resultado(dado_enemigo)
	_actor_jugador.reaccionar(dano_jugador, dano_enemigo, _pv_jugador == 0, _pv_enemigo == 0)
	_actor_enemigo.reaccionar(dano_enemigo, dano_jugador, _pv_enemigo == 0, _pv_jugador == 0)

	var mensaje := "Empate. Ambos conservan sus puntos de vida."
	var color := COLOR_NEUTRO
	var resultado_turno := ""
	var sonido_turno: AudioStream
	if _pv_jugador == 0:
		resultado_turno = "derrota"
		mensaje = "El Confinado te golpea. Te quedaste sin vida."
		color = COLOR_DANO
		sonido_turno = SONIDO_DERROTA
	elif _pv_enemigo == 0:
		resultado_turno = "victoria"
		mensaje = "Derrotaste al Confinado. Lleva la señal a la Estación SIA."
		color = COLOR_ACIERTO
		sonido_turno = SONIDO_VICTORIA
	elif dano_jugador > 0:
		mensaje = "El Confinado te golpea. Pierdes 1 PV."
		color = COLOR_DANO
		sonido_turno = SONIDO_METAL
	elif dano_enemigo > 0:
		mensaje = "Tu golpe le quita 1 PV al Confinado."
		color = COLOR_ACIERTO
		sonido_turno = SONIDO_GOLPE

	_resultado = resultado_turno
	_mostrar_estado(mensaje, color)
	if sonido_turno:
		_sonido_resultado.stream = sonido_turno
		_sonido_resultado.volume_db = _volumen_resultado_db - (9.0 if resultado_turno == "derrota" else 0.0)
		_sonido_resultado.play()
		_resaltar_impacto(dano_jugador > 0, resultado_turno == "victoria")
	_marcar_audio_turno(dano_jugador, dano_enemigo, resultado_turno)
	turno_resuelto.emit(dado_jugador, dado_enemigo, impulso, dano_jugador, dano_enemigo)
	if not resultado_turno.is_empty():
		terminado.emit(resultado_turno)
	elif get_viewport().gui_get_focus_owner() == null:
		var accion := _tirada_impulsada if usar_energia and not _tirada_impulsada.disabled else _tirada_normal
		accion.grab_focus()


func _abandonar() -> void:
	if not _resultado.is_empty():
		return
	_resultado = "abandono"
	_detener_efectos()
	MusicaFondo.marca(&"retirada", 0)
	_actor_jugador.reiniciar()
	_reiniciar.disabled = true
	_mostrar_estado("Te retiras de Contención.", COLOR_NEUTRO)
	await _actor_enemigo.observar_retirada()
	_reiniciar.disabled = false
	if _reiniciar.visible:
		_reiniciar.grab_focus()
	terminado.emit(_resultado)


## Marcas AUD-02 alineadas con la resolución del turno (AV-REV-01 #3): el golpe
## del orquestador suena en el mismo cuadro que el impacto de Nicolain.
func _marcar_audio_turno(dano_jugador: int, dano_enemigo: int, resultado_turno: String) -> void:
	if dano_jugador > 0:
		MusicaFondo.marca(&"contacto", 1)
	elif dano_enemigo > 0:
		MusicaFondo.marca(&"dano", 0)
	else:
		MusicaFondo.marca(&"defensa", 0)
	if resultado_turno == "victoria":
		get_tree().create_timer(0.36, false).timeout.connect(MusicaFondo.marca.bind(&"aro_suelo", 3))
	elif resultado_turno == "derrota":
		get_tree().create_timer(0.36, false).timeout.connect(MusicaFondo.marca.bind(&"victoria", 0))


func _ajustar_particulas() -> void:
	_particulas.position = _interfaz.size * 0.5
	_particulas.emission_rect_extents = _particulas.position + Vector2(80, 45)


func _resaltar_impacto(golpe_al_jugador: bool, victoria: bool) -> void:
	_apagar_impactos()
	var objetivo := _impacto_jugador if golpe_al_jugador else _impacto_enemigo
	objetivo.color = COLOR_IMPACTO
	objetivo.modulate.a = 0.90
	_pulso_impacto = create_tween().set_parallel()
	_pulso_impacto.tween_property(objetivo, "modulate:a", 0.0, 0.42)
	if victoria:
		_impacto_jugador.color = COLOR_ACIERTO
		_impacto_jugador.modulate.a = 0.65
		_pulso_impacto.tween_property(_impacto_jugador, "modulate:a", 0.0, 0.86)


func _apagar_impactos() -> void:
	if _pulso_impacto and _pulso_impacto.is_running():
		_pulso_impacto.kill()
	_impacto_jugador.modulate.a = 0.0
	_impacto_enemigo.modulate.a = 0.0


func _detener_efectos() -> void:
	if _animacion_tirada and _animacion_tirada.is_running():
		_animacion_tirada.kill()
		_dado_jugador.restaurar()
		_dado_enemigo.restaurar()
	_animacion_tirada = null
	_sonido_tirada.stop()
	_sonido_resultado.stop()
	_apagar_impactos()


func _energia_disponible() -> int:
	return energia_inicial - _energia_gastada


func _mostrar_estado(mensaje: String, color: Color) -> void:
	var finalizado := not _resultado.is_empty()
	_ronda.text = "RONDA %02d" % _numero_ronda if _numero_ronda > 0 else "ENCUENTRO"
	_vida_jugador.value = _pv_jugador
	_vida_enemigo.value = _pv_enemigo
	_texto_vida_jugador.text = "%d / %d PV" % [_pv_jugador, vida_inicial]
	_texto_vida_enemigo.text = "%d / %d PV" % [_pv_enemigo, vida_inicial]
	_energia.text = "ENERGÍA  %d" % _energia_disponible()
	_mensaje.text = mensaje
	_mensaje.add_theme_color_override(&"font_color", color)
	_tirada_normal.disabled = finalizado
	_tirada_impulsada.disabled = finalizado or _energia_disponible() < COSTE_IMPULSO
	_salir.disabled = finalizado
	if finalizado and _reiniciar.visible and not _reiniciar.disabled:
		_reiniciar.grab_focus()
