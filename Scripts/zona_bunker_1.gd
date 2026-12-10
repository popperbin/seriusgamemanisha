extends Area2D

@export_file("*.tscn") var escena_bunker: String = ""
@export var numero_bunker: int = 1

var jugador_cerca: bool = false

func _ready() -> void:
	body_entered.connect(_al_entrar)
	body_exited.connect(_al_salir)

func _al_entrar(body: Node2D) -> void:
	if body.name == "Jugador":
		jugador_cerca = true
		print("Cerca del Búnker ", numero_bunker, " - Presiona A / Enter")

func _al_salir(body: Node2D) -> void:
	if body.name == "Jugador":
		jugador_cerca = false

func _process(_delta: float) -> void:
	if jugador_cerca and Input.is_action_just_pressed("ui_accept"):
		if escena_bunker != "" and ResourceLoader.exists(escena_bunker):
			get_tree().change_scene_to_file(escena_bunker)
		else:
			print("¡Entrando al Búnker ", numero_bunker, "!")
