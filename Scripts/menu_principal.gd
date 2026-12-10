extends Control

const RUTA_MAPA: String = "res://Scenes/mapa_completo.tscn"

@onready var boton_jugar: Button = find_child("BotonJugar", true, false)
@onready var boton_salir: Button = find_child("BotonSalir", true, false)
@onready var cortina_negra: ColorRect = find_child("CortinaNegra", true, false)

var iniciando_partida: bool = false

func _ready() -> void:
	boton_jugar.grab_focus()
	boton_jugar.pressed.connect(_on_boton_jugar_pressed)
	boton_salir.pressed.connect(_on_boton_salir_pressed)
	
	# Asegura que la cortina arranque transparente al abrir el menú
	if cortina_negra:
		cortina_negra.modulate.a = 0.0

func _on_boton_jugar_pressed() -> void:
	# Evita que el jugador haga doble clic durante la espera
	if iniciando_partida:
		return
	iniciando_partida = true
	
	# Desactiva los botones y da feedback visual inmediato
	boton_jugar.disabled = true
	boton_salir.disabled = true
	boton_jugar.text = "CARGANDO..."
	
	# Fundido a negro suave de 1.2 segundos
	if cortina_negra:
		var tween := create_tween()
		tween.tween_property(cortina_negra, "modulate:a", 1.0, 1.2)
		await tween.finished
	
	# Pausa extra de 0.6 segundos en negro antes de mostrar el desierto (total: 1.8 s)
	await get_tree().create_timer(0.6).timeout
	get_tree().change_scene_to_file(RUTA_MAPA)

func _on_boton_salir_pressed() -> void:
	get_tree().quit()
