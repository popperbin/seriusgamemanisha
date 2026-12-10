extends PathFollow2D

# Ajusta estos 3 valores (entre 0.0 y 1.0) según dónde queden los 3 búnkeres en tu línea morada
@export var paradas_bunkeres: Array[float] = [0.0, 0.35, 0.70]
@export var escenas_bunkeres: Array[String] = [
	"res://bunker_1.tscn",
	"res://bunker_2.tscn",
	"res://bunker_3.tscn"
]
@export var velocidad: float = 300.0

var indice_actual: int = 0
var moviendose: bool = false
var objetivo: float = 0.0

func _ready() -> void:
	progress_ratio = paradas_bunkeres[0]

func _process(delta: float) -> void:
	if moviendose:
		var longitud_total: float = get_parent().curve.get_baked_length()
		progress_ratio = move_toward(progress_ratio, objetivo, (velocidad / longitud_total) * delta)
		
		# Voltea el sprite según si va hacia atrás o adelante en la ruta
		if objetivo < progress_ratio:
			$Jugador.flip_h = true
		elif objetivo > progress_ratio:
			$Jugador.flip_h = false
			
		if is_equal_approx(progress_ratio, objetivo):
			moviendose = false
	else:
		# Flecha Derecha / D: avanza al siguiente búnker
		if Input.is_action_just_pressed("ui_right") and indice_actual < paradas_bunkeres.size() - 1:
			indice_actual += 1
			objetivo = paradas_bunkeres[indice_actual]
			moviendose = true
		# Flecha Izquierda / A: regresa al búnker anterior
		elif Input.is_action_just_pressed("ui_left") and indice_actual > 0:
			indice_actual -= 1
			objetivo = paradas_bunkeres[indice_actual]
			moviendose = true
		# Enter / Espacio: entra al búnker donde estás parado
		elif Input.is_action_just_pressed("ui_accept"):
			get_tree().change_scene_to_file(escenas_bunkeres[indice_actual])
