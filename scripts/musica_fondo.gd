extends Node

enum Pista { MENU, EXTERIOR, BUNQUER }

const PISTAS := {
	Pista.MENU: preload("res://assets/audio/aud_01/ogg/tema_principal_p1_camara.ogg"),
	Pista.EXTERIOR: preload("res://assets/audio/aud_02/ogg/aud02_mus_exterior_exploracion.ogg"),
	Pista.BUNQUER: preload("res://assets/audio/aud_02/ogg/aud02_mus_almacen_pulso.ogg"),
}

var _reproductor := AudioStreamPlayer.new()
var _posicion_exterior := 0.0


func _ready() -> void:
	_reproductor.bus = &"Musica"
	add_child(_reproductor)


func _exit_tree() -> void:
	_reproductor.stop()
	_reproductor.stream = null


func reproducir(pista: Pista, desde := 0.0) -> void:
	var audio: AudioStream = PISTAS[pista]
	if _reproductor.playing:
		if _reproductor.stream == audio:
			return
		if _reproductor.stream == PISTAS[Pista.EXTERIOR]:
			_posicion_exterior = _reproductor.get_playback_position()
	_reproductor.stop()
	_reproductor.stream = audio
	_reproductor.play(desde)


func reanudar_exterior() -> void:
	reproducir(Pista.EXTERIOR, _posicion_exterior)
