extends Node2D

signal acceso(id: String)

const PIEZAS := [
	"pieza_1_arriba_izquierda", "pieza_2_arriba_derecha",
	"pieza_3_abajo_izquierda", "pieza_4_abajo_derecha"
]

@onready var cartografo: AnimatedSprite2D = $Pantalla/Mundo/Avatar/Cartografo
var rumbo := "sur"


func _physics_process(_delta: float) -> void:
	var paso: Vector2 = $CharacterBody2D.get_real_velocity()
	if paso.is_zero_approx():
		cartografo.play("reposo_" + rumbo)
		return
	if absf(paso.x) > absf(paso.y):
		rumbo = "este" if paso.x > 0 else "oeste"
	else:
		rumbo = "sur" if paso.y > 0 else "norte"
	cartografo.play("caminar_" + rumbo)


func _ready() -> void:
	ajustar_pantalla()
	get_viewport().size_changed.connect(ajustar_pantalla)
	for i in PIEZAS.size():
		var ruta := "res://assets/mapa_exterior/%s.png" % PIEZAS[i]
		if ResourceLoader.exists(ruta):
			var pieza := $Pantalla/Mundo/Terreno.get_child(i) as Sprite2D
			pieza.texture = load(ruta)


func _unhandled_input(event: InputEvent) -> void:
	if not is_visible_in_tree() or event.is_echo():
		return
	var tecla_e: bool = event is InputEventKey and event.keycode == KEY_E and event.pressed
	if not tecla_e and not event.is_action_pressed("ui_accept"):
		return
	for zona: Area2D in $Accesos.get_children():
		if zona.overlaps_body($CharacterBody2D):
			get_viewport().set_input_as_handled()
			acceso.emit(String(zona.name))
			return


func activar_exterior(activo: bool) -> void:
	visible = activo
	process_mode = Node.PROCESS_MODE_INHERIT if activo else Node.PROCESS_MODE_DISABLED
	$Pantalla/Mundo/Avatar/Camera2D.enabled = activo
	if activo:
		$Pantalla/Mundo/Avatar/Camera2D.make_current()
		$Pantalla/Mundo/Avatar/Camera2D.reset_smoothing()

func ajustar_pantalla() -> void:
	$Pantalla.size = get_viewport_rect().size
