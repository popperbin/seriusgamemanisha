extends Control

# La carta de Chanty ocupa 4032 × 2268 unidades. Compartimos las texturas
# de Terreno y proyectamos las posiciones de puertas y jugador con la misma escala.
const TAMANO := Vector2(258, 144)
const MUNDO := Vector2(4032, 2268)
@onready var mapa := get_parent()
@onready var jugador: CharacterBody2D = mapa.get_node("CharacterBody2D")
@onready var piezas := mapa.get_node("Pantalla/Mundo/Terreno").get_children()
@onready var puertas := mapa.get_node("Accesos").get_children()

func _ready() -> void:
	get_viewport().size_changed.connect(_alinear)
	_alinear()

func _alinear() -> void:
	position = Vector2(8, get_viewport_rect().size.y - TAMANO.y - 8)
	size = TAMANO

func proyectar(punto: Vector2) -> Vector2:
	return TAMANO/2 + punto * (TAMANO.y / MUNDO.y)

func _process(_delta: float) -> void:
	queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(Vector2(-3,-3), TAMANO+Vector2(6,6)),Color("#cbb588"))
	draw_rect(Rect2(Vector2.ZERO,TAMANO), Color("#232b28"))
	var mitad := MUNDO * 0.5 * (TAMANO.y / MUNDO.y)
	for pieza: Sprite2D in piezas:
		draw_texture_rect(pieza.texture, Rect2(proyectar(pieza.global_position)-mitad/2,mitad),false)
	for i in puertas.size():
		var punto := proyectar(puertas[i].global_position)
		draw_circle(punto,7,Color("#262b25"))
		draw_string(ThemeDB.fallback_font,punto+Vector2(-4,4),str(i+1),HORIZONTAL_ALIGNMENT_LEFT,-1,12,Color("#efd49b"))
	var aqui := proyectar(jugador.global_position)
	draw_circle(aqui,4,Color("#152520"))
	draw_rect(Rect2(aqui-Vector2(2,2),Vector2(5,5)),Color("#32fb77"))
