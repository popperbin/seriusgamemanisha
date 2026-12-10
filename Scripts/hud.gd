extends CanvasLayer

const ANCHO_MAPA: float = 4043.0
const ALTO_MAPA: float = 2300.0

@onready var viewport_minimapa: SubViewport = find_child("ViewportMinimapa", true, false)
@onready var camara_minimapa: Camera2D = find_child("CamaraMinimapa", true, false)
@onready var contenedor_minimapa: SubViewportContainer = find_child("SubViewportContainer", true, false)
@onready var punto_jugador: ColorRect = find_child("PuntoJugador", true, false)
@onready var jugador: CharacterBody2D = get_parent().find_child("Jugador", true, false)

func _ready() -> void:
	await get_tree().process_frame
	
	if viewport_minimapa and camara_minimapa:
		viewport_minimapa.world_2d = get_tree().root.world_2d
		camara_minimapa.global_position = Vector2.ZERO
		camara_minimapa.enabled = true
		
		var tamano_cuadro: Vector2 = Vector2(viewport_minimapa.size)
		if tamano_cuadro.x > 0 and tamano_cuadro.y > 0:
			var zoom_final: float = min(tamano_cuadro.x / ANCHO_MAPA, tamano_cuadro.y / ALTO_MAPA)
			camara_minimapa.zoom = Vector2(zoom_final, zoom_final)

func _process(_delta: float) -> void:
	if is_instance_valid(jugador) and is_instance_valid(punto_jugador) and is_instance_valid(contenedor_minimapa):
		punto_jugador.size = Vector2(6, 6)
		
		var porcentaje_x: float = (jugador.global_position.x + (ANCHO_MAPA / 2.0)) / ANCHO_MAPA
		var porcentaje_y: float = (jugador.global_position.y + (ALTO_MAPA / 2.0)) / ALTO_MAPA
		
		var pos_x: float = clamp(porcentaje_x, 0.0, 1.0) * contenedor_minimapa.size.x
		var pos_y: float = clamp(porcentaje_y, 0.0, 1.0) * contenedor_minimapa.size.y
		
		# Usa global_position para que caiga exactamente encima del minimapa en la esquina inferior izquierda
		punto_jugador.global_position = contenedor_minimapa.global_position + Vector2(pos_x, pos_y) - (punto_jugador.size / 2.0)
