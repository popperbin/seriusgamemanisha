extends "res://assets/audio/aud_02/orquestador_aud02.gd"

signal marca(evento: StringName, cuadro: int)

const TEMAS := ["menu_p1", "menu_p2", "menu_p3"]
const FIRMAS := {
	"sia": "sia_880", "retransmision_sia": "sia_880", "modulo_local": "sia_884",
	"utopia": "utopia_240", "emergencia": "emergencia_555",
	"desconocido": "desconocida", "refugio_07": "refugio_07",
}
var variante := 0
var anterior := ""

func _ready() -> void:
	super()
	conectar_audio_partida(self)

func contexto(pantalla: String) -> void:
	_sintonia_player.stop()
	if pantalla != anterior:
		cancelar_combate()
	match pantalla:
		"menu", "sonido", "ayuda":
			reproducir_musica(TEMAS[variante])
			detener_ambiente()
		"radio":
			detener_musica()
			reproducir_ambiente("sia_espera")
			reproducir_sintonia(&"barrido")
		"contencion":
			cambiar_contexto("contencion_combate")
			if anterior == "entrada":
				reproducir_sfx(&"entrada_bunker")
		"final":
			cambiar_contexto("epilogo_silencio")
		"archivo":
			cambiar_contexto("personajes")
		"mochila":
			cambiar_contexto("mochila")
			reproducir_ui(&"mochila_abrir")
		"intro", "almacen", "laboratorio", "exterior", "derrota", "victoria":
			cambiar_contexto(pantalla, 0.5, anterior in ["entrada", "resultado"])
			if anterior == "mochila":
				reproducir_ui(&"mochila_cerrar")
		_:
			detener_musica()
			detener_ambiente()
	anterior = pantalla
	if pantalla in ["exterior", "contencion", "almacen", "laboratorio"]:
		marca.emit(StringName(pantalla), 0)

func emisor(id: String) -> void:
	if id == "refugio_07":
		cambiar_contexto("refugio_07")
	if FIRMAS.has(id):
		reproducir_sintonia(FIRMAS[id])

func muestra_institucion(id: String) -> void:
	detener_musica()
	reproducir_ambiente(id + "_espera")
	emisor(id)

func marca_actor(evento: StringName, cuadro: int) -> void:
	marca.emit(evento, cuadro)
