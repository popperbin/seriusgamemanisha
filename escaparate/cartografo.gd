extends Node2D

const PERSONAJE := preload("res://assets/art_char_01/cartografo/cartografo.tscn")
const ACCIONES := [
	"reposo_sur", "reposo_norte", "reposo_este", "reposo_oeste",
	"caminar_sur", "caminar_norte", "caminar_este", "caminar_oeste",
	"radio", "interaccion", "sorpresa", "victoria", "dano", "derrota"
]

var pendientes := ACCIONES.duplicate()
var verificar := "--verificar" in OS.get_cmdline_user_args()


func _ready() -> void:
	for i in ACCIONES.size():
		var nombre: String = ACCIONES[i]
		var actor: AnimatedSprite2D = PERSONAJE.instantiate()
		var pie := Vector2(125 + (i % 7) * 170, 283 + floori(i / 7.0) * 315)
		actor.position = pie
		actor.scale = Vector2(5, 5)
		add_child(actor)
		actor.animation_looped.connect(registrar.bind(nombre))
		actor.animation_finished.connect(fin_gesto.bind(actor, nombre))
		actor.play(nombre)
		var rotulo := Label.new()
		rotulo.text = nombre.replace("_", " ").replace("dano", "daño").replace("interaccion", "interacción")
		rotulo.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		rotulo.position = pie + Vector2(-80, 10)
		rotulo.size.x = 160
		add_child(rotulo)
	if verificar:
		await get_tree().create_timer(5).timeout
		if not pendientes.is_empty():
			push_error("Animaciones pendientes: %s" % str(pendientes))
			get_tree().quit(1)


func registrar(nombre: String) -> void:
	pendientes.erase(nombre)
	if verificar and pendientes.is_empty():
		print("ART-CHAR-01 OK: 14 animaciones completaron su ciclo en Godot.")
		get_tree().quit()


func fin_gesto(actor: AnimatedSprite2D, nombre: String) -> void:
	registrar(nombre)
	if not verificar:
		await get_tree().create_timer(0.8).timeout
		actor.stop()
		actor.play(nombre)
