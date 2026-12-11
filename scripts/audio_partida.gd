extends Node

## AUD-02 puede suscribirse aquí. Los productores de eventos conservan el reloj.
signal marca(evento: StringName, cuadro: int)
const BASE := "res://assets/audio/aud_01/ogg/"
const TEMAS := ["tema_principal_p1_camara","tema_principal_p2_analogico","tema_principal_p3_sintesis"]
const DIRECCIONES := ["dir_A_jrpg_acustico","dir_B_retrofuturismo_industrial","dir_C_ambiental_melancolico"]
var variante := 0
var canales := {}

func _ready() -> void:
	for bus in ["Musica","Ambiente","Radio"]:
		var canal := AudioStreamPlayer.new()
		canal.bus = bus
		add_child(canal)
		canales[bus] = canal

func reproducir(bus: String, id: String, reiniciar := false) -> void:
	var canal: AudioStreamPlayer = canales[bus]
	if id.is_empty():
		canal.stop()
		return
	var pista := load(BASE + id + ".ogg") as AudioStream
	if canal.stream != pista or not canal.playing or reiniciar:
		canal.stream = pista
		canal.play()

func contexto(pantalla: String) -> void:
	reproducir("Radio","")
	var musica := ""
	var ambiente := ""
	match pantalla:
		"menu","sonido": musica = TEMAS[variante]
		"exterior","mochila": musica = DIRECCIONES[0]
		"almacen": musica = DIRECCIONES[2]
		"laboratorio": musica = DIRECCIONES[1]
		"contencion": ambiente = "contencion_ambiente_boceto"
		"intro": reproducir("Radio","intro_llamada_boceto")
		"radio":
			ambiente = "sia_espera_bucle"
			reproducir("Radio","sintonia_barrido_son03")
		"victoria": musica = TEMAS[variante]
	reproducir("Musica",musica)
	reproducir("Ambiente",ambiente)
	marca.emit(StringName(pantalla),0)

func emisor(id: String) -> void:
	match id:
		"sia": reproducir("Radio","sia_firma_son02",true)
		"modulo_local": reproducir("Radio","sia_modulo_degradado",true)
		"utopia": reproducir("Radio","utopia_firma",true)
		"desconocido","refugio_07": reproducir("Radio","sintonia_barrido_son03",true)

func muestra_institucion(id: String) -> void:
	reproducir("Musica","")
	reproducir("Ambiente",id+"_espera_bucle")
	emisor(id)

func marca_actor(evento: StringName, cuadro: int) -> void:
	marca.emit(evento,cuadro)
