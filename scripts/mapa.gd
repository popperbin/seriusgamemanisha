extends Node2D

signal acceso(id: String)
signal pisada(evento: StringName, cuadro: int)

@onready var cartografo: AnimatedSprite2D = $Pantalla/Mundo/Avatar/Cartografo
var rumbo := "sur"


func _physics_process(_delta: float) -> void:
	var paso: Vector2 = $CharacterBody2D.get_real_velocity()
	if paso.is_zero_approx():
		cartografo.play("reposo_" + rumbo)
		return
	var direccion: Vector2 = $CharacterBody2D.direccion_visual
	if absf(direccion.x) > absf(direccion.y):
		rumbo = "este" if direccion.x > 0 else "oeste"
	else:
		rumbo = "sur" if direccion.y > 0 else "norte"
	cartografo.play("caminar_" + rumbo)


func _ready() -> void:
	cartografo.frame_changed.connect(func():
		if is_visible_in_tree() and str(cartografo.animation).begins_with("caminar_") and cartografo.frame in [0,3]:
			pisada.emit(&"paso",cartografo.frame)
	)
	ajustar_pantalla()
	get_viewport().size_changed.connect(ajustar_pantalla)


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
