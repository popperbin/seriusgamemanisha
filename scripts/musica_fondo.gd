extends "res://assets/audio/aud_02/orquestador_aud02.gd"

## Audio de MATNICHAN (autoload `MusicaFondo`).
##
## INT-04: un único controlador. Conserva la API de Nicolain
## (`reproducir(Pista)`, `reanudar_exterior()`) y la delega en el orquestador
## AUD-02 (51 pistas, cinco buses, marcas de sincronía). Las marcas de actor
## (`paso`, `radio`, `interaccion`) y de combate (`impulso`, `preparacion`,
## `contacto`, `dano`, `defensa`, `aro_suelo`, `victoria`, `retirada`) entran
## por `marca()`.

signal marca_emitida(evento: StringName, cuadro: int)

enum Pista { MENU, EXTERIOR, BUNQUER }

const FIRMAS := {
	"sia": &"sia_880", "retransmision_sia": &"sia_880", "modulo_local": &"sia_884",
	"utopia": &"utopia_240", "emergencia": &"emergencia_555",
	"desconocido": &"desconocida", "refugio_07": &"refugio_07",
}

var contexto_actual := ""
var _posicion_exterior := 0.0


func reproducir(pista: Pista, _desde := 0.0) -> void:
	match pista:
		Pista.MENU:
			contexto("menu")
		Pista.EXTERIOR:
			contexto("exterior")
		Pista.BUNQUER:
			contexto("contencion_combate")


func contexto(id: String) -> void:
	if id == contexto_actual:
		return
	if _musica_actual_id == "exterior":
		_posicion_exterior = _reproductor_musica().get_playback_position()
	var desde_instalacion := contexto_actual in ["almacen", "laboratorio", "contencion_combate"]
	if contexto_actual == "contencion_combate" and id != "contencion_combate":
		# AV-REV-01 #7: dejamos terminar el rebote de `aro_suelo` antes de cortar.
		get_tree().create_timer(1.15, false).timeout.connect(_cortar_combate_si_salio)
	_sintonia_player.stop()
	cambiar_contexto(id, 0.85, desde_instalacion or (id in ["almacen", "laboratorio"]))
	if id == "contencion_combate" and not desde_instalacion:
		reproducir_sfx(&"entrada_bunker")
	contexto_actual = id
	marca(StringName("contencion" if id == "contencion_combate" else id), 0)


func reanudar_exterior() -> void:
	var posicion := _posicion_exterior
	contexto("exterior")
	if posicion > 0.0:
		_reproductor_musica().seek(posicion)


func instalacion(id: String) -> void:
	contexto("contencion_combate" if id == "contencion" else id)


func marca(evento: StringName, cuadro: int) -> void:
	al_marca_int02(evento, cuadro)
	marca_emitida.emit(evento, cuadro)


func emisor(quien: String) -> void:
	if quien == "refugio_07":
		cambiar_contexto("refugio_07")
		contexto_actual = "refugio_07"
	if FIRMAS.has(quien):
		reproducir_sintonia(FIRMAS[quien])


func cama_radio() -> void:
	# AV-REV-01 #10: la lectura conserva una cama de espera en vez de silencio.
	reproducir_ambiente("sia_espera", 0.4)


func aviso_radio() -> void:
	# AV-REV-01 #9: el aviso suena cuando llega una transmisión nueva.
	reproducir_sintonia(&"aviso")


func _cortar_combate_si_salio() -> void:
	if contexto_actual != "contencion_combate":
		cancelar_combate()


func _reproductor_musica() -> AudioStreamPlayer:
	return _musica_b if _musica_activa == 1 else _musica_a


## Cierre ordenado (INT-04). Los avisos «resources still in use at exit» de
## CLOUD-01 eran reproducciones OGG que el AudioServer conservaba porque los
## reproductores se detenían en el mismo cuadro del `quit()`. Se detienen y
## se vacían primero, y el motor sale dos cuadros después.
func salir(codigo := 0) -> void:
	for p in [_musica_a, _musica_b, _ambiente_a, _ambiente_b, _sfx_combate, _sfx_pasos, _ui_player, _sintonia_player]:
		if is_instance_valid(p):
			p.stop()
			p.stream = null
	if _tween_musica:
		_tween_musica.kill()
	if _tween_ambiente:
		_tween_ambiente.kill()
	for i in 3:
		await get_tree().process_frame
	get_tree().quit(codigo)
