extends Node2D
## Banco de pruebas de los efectos (no es parte del juego). Abre vfx/demo_vfx.tscn y pulsa F6.
## Los disparos se repiten cada 2,5 s. 1 destello · 2 impacto · 3 recogida hacia la barra · 4 detener ambientes.
## Con `-- --captura=ruta.png` guarda una captura a los 1,2 s (o `--t=segundos`) y se cierra (para revisar sin abrir el editor).

const ESCENAS := {
	niebla = preload("res://vfx/niebla.tscn"),
	polvo = preload("res://vfx/polvo.tscn"),
	chispas = preload("res://vfx/chispas.tscn"),
	lluvia = preload("res://vfx/lluvia.tscn"),
	destello = preload("res://vfx/destello.tscn"),
	impacto = preload("res://vfx/impacto.tscn"),
	recogida = preload("res://vfx/recogida.tscn"),
}

var _ambientes: Array[Node] = []
var _barra := Vector2(1180, 40)


func _ready() -> void:
	var fondo := ColorRect.new()
	fondo.color = Color("#1b1a1f")
	fondo.size = Vector2(1280, 720)
	add_child(fondo)
	_ambiente("polvo", Vector2(40, 60), {area = Vector2(380, 300)})
	_ambiente("chispas", Vector2(460, 120), {area = Vector2(340, 300)})
	_ambiente("lluvia", Vector2(860, 80), {area = Vector2(380, 340)})
	var niebla: Control = ESCENAS.niebla.instantiate()
	niebla.position = Vector2(0, 480)
	niebla.size = Vector2(1280, 200)
	add_child(niebla)
	_ambientes.append(niebla)
	var barra := ColorRect.new()
	barra.color = Color("#2f6b4f")
	barra.position = _barra - Vector2(60, 8)
	barra.size = Vector2(120, 16)
	add_child(barra)
	_disparos()
	var reloj := Timer.new()
	reloj.wait_time = 2.5
	reloj.autostart = true
	reloj.timeout.connect(_disparos)
	add_child(reloj)
	var espera := 1.2
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--t="):
			espera = arg.trim_prefix("--t=").to_float()
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--captura="):
			await get_tree().create_timer(espera).timeout
			get_viewport().get_texture().get_image().save_png(arg.trim_prefix("--captura="))
			get_tree().quit()


func _ambiente(nombre: String, pos: Vector2, props: Dictionary) -> void:
	var n: Node2D = ESCENAS[nombre].instantiate()
	n.position = pos
	for k in props:
		n.set(k, props[k])
	add_child(n)
	_ambientes.append(n)


func _disparos() -> void:
	_uno("destello", Vector2(220, 560))
	_uno("impacto", Vector2(640, 560), {semilla = randi()})
	_uno("recogida", Vector2(1000, 600), {destino = _barra, espera = 0.6})


func _uno(nombre: String, pos: Vector2, props := {}) -> void:
	var n: Node2D = ESCENAS[nombre].instantiate()
	n.position = pos
	for k in props:
		n.set(k, props[k])
	add_child(n)


func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed:
		match e.keycode:
			KEY_1: _uno("destello", get_global_mouse_position())
			KEY_2: _uno("impacto", get_global_mouse_position(), {semilla = randi(), angulo = randf() * TAU})
			KEY_3: _uno("recogida", get_global_mouse_position(), {destino = _barra, espera = 0.3})
			KEY_4:
				for a in _ambientes:
					if is_instance_valid(a):
						a.detener()
