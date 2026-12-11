extends Control

const DURACION_RESPIRACION := 1.6
const AMPLITUD_RESPIRACION := 0.04

## La pose se usa durante la prueba y como reposo si el recurso no trae ese clip.
@export var pose_provisional: Texture2D
## Clips opcionales de combate. Ataque, daño y victoria usan ataque, dano y victoria.
@export var animaciones: SpriteFrames
@export var clip_reposo: StringName = &"reposo"
@export var clip_tirada: StringName = &"tirada"
@export var clip_derrota: StringName = &"muerte"
@export var escala_sprite := 2.5
@export var lado_enemigo := false
@export var respiracion_en_reposo := false

@onready var _cuerpo: Node2D = $Piso/Cuerpo
@onready var _sprite: AnimatedSprite2D = $Piso/Cuerpo/Sprite

var _movimiento: Tween
var _pose_final := false
var _tiempo_reposo := 0.0


func _ready() -> void:
	var fotogramas := animaciones.duplicate() as SpriteFrames if animaciones != null else SpriteFrames.new()
	if not fotogramas.has_animation(clip_reposo):
		fotogramas.add_animation(clip_reposo)
	if fotogramas.get_frame_count(clip_reposo) == 0 and pose_provisional != null:
		fotogramas.add_frame(clip_reposo, pose_provisional)
	for clip in [clip_tirada, clip_derrota, &"ataque", &"dano", &"defensa", &"impulso", &"victoria", &"retirada"]:
		if fotogramas.has_animation(clip):
			fotogramas.set_animation_loop(clip, false)
	_sprite.sprite_frames = fotogramas
	_sprite.scale = Vector2.ONE * escala_sprite
	_sprite.animation_changed.connect(_alinear_pies)
	_sprite.frame_changed.connect(_alinear_pies)
	_sprite.animation_finished.connect(_terminar_clip)
	set_process(respiracion_en_reposo)
	reiniciar()


func _process(delta: float) -> void:
	var en_movimiento := _movimiento != null and _movimiento.is_running()
	if _pose_final or en_movimiento or _sprite.animation != clip_reposo:
		_tiempo_reposo = 0.0
		_sprite.scale.y = escala_sprite
		return

	_tiempo_reposo = fmod(_tiempo_reposo + delta, DURACION_RESPIRACION)
	var fase := TAU * _tiempo_reposo / DURACION_RESPIRACION
	var respiracion := (1.0 - cos(fase)) * 0.5
	_sprite.scale.y = escala_sprite * (1.0 + respiracion * AMPLITUD_RESPIRACION)


func reiniciar() -> void:
	_pose_final = false
	_restaurar_pose()
	_reproducir(clip_reposo)


func preparar_tirada(usar_energia := false) -> void:
	_restaurar_pose()
	if usar_energia and _reproducir(&"impulso"):
		return
	if _reproducir(clip_tirada):
		return

	_reproducir(clip_reposo)
	_movimiento = create_tween()
	_movimiento.tween_property(_cuerpo, "position", Vector2(_hacia_rival() * 8.0, -7), 0.13)
	_movimiento.tween_property(_cuerpo, "position", Vector2.ZERO, 0.23).set_trans(Tween.TRANS_CUBIC)


func reaccionar(dano_recibido: int, dano_causado: int, derrotado: bool, victoria := false) -> void:
	_restaurar_pose()
	if derrotado:
		_pose_final = true
		if not _reproducir(clip_derrota):
			_caer()
	elif dano_recibido > 0:
		if not _reproducir(&"dano"):
			_retroceder()
	elif dano_causado > 0:
		if victoria and _reproducir(&"victoria"):
			_pose_final = lado_enemigo
			return
		if not _reproducir(&"ataque"):
			_avanzar()
	elif not _reproducir(&"defensa"):
		_reproducir(clip_reposo)
		if lado_enemigo:
			_inclinar(-0.12, 0.28)


func observar_retirada() -> void:
	_restaurar_pose()
	if _reproducir(&"retirada"):
		await _sprite.animation_finished
	else:
		_reproducir(clip_reposo)
		if lado_enemigo:
			_inclinar(0.08, 0.40)
			await _movimiento.finished


func _avanzar() -> void:
	_reproducir(clip_reposo)
	_movimiento = create_tween()
	_movimiento.tween_property(_cuerpo, "position", Vector2(_hacia_rival() * 18.0, -5), 0.10)
	_movimiento.tween_property(_cuerpo, "position", Vector2.ZERO, 0.22).set_trans(Tween.TRANS_CUBIC)


func _inclinar(angulo: float, duracion: float) -> void:
	_movimiento = create_tween().set_trans(Tween.TRANS_SINE)
	_movimiento.tween_property(_cuerpo, "rotation", _hacia_rival() * angulo, duracion / 2.0)
	_movimiento.tween_property(_cuerpo, "rotation", 0.0, duracion / 2.0)


func _retroceder() -> void:
	_reproducir(clip_reposo)
	_cuerpo.position.x = -_hacia_rival() * 19.0
	_cuerpo.rotation = -_hacia_rival() * 0.13
	_cuerpo.modulate = Color(1.0, 0.48, 0.38)
	_movimiento = create_tween().set_parallel().set_trans(Tween.TRANS_CUBIC)
	_movimiento.tween_property(_cuerpo, "position", Vector2.ZERO, 0.25)
	_movimiento.tween_property(_cuerpo, "rotation", 0.0, 0.25)
	_movimiento.tween_property(_cuerpo, "modulate", Color.WHITE, 0.25)


func _caer() -> void:
	_reproducir(clip_reposo)
	var giro := -_hacia_rival() * (0.45 if lado_enemigo else 1.22)
	var altura := _sprite.offset.x * _sprite.scale.x * absf(sin(giro))
	_cuerpo.modulate = Color(1.0, 0.43, 0.34)
	_movimiento = create_tween().set_parallel().set_trans(Tween.TRANS_QUAD)
	_movimiento.tween_property(_cuerpo, "rotation", giro, 0.40)
	_movimiento.tween_property(_cuerpo, "position", Vector2(-_hacia_rival() * 22.0, altura), 0.40)
	_movimiento.tween_property(_cuerpo, "scale:y", 0.52 if lado_enemigo else 0.88, 0.40)
	_movimiento.tween_property(_cuerpo, "modulate", Color(0.48, 0.43, 0.39, 0.67), 0.52)


func _restaurar_pose() -> void:
	if _movimiento != null:
		_movimiento.kill()
		_movimiento = null
	_cuerpo.position = Vector2.ZERO
	_cuerpo.rotation = 0.0
	_cuerpo.scale = Vector2.ONE
	_cuerpo.modulate = Color.WHITE


func _reproducir(clip: StringName) -> bool:
	if not _sprite.sprite_frames.has_animation(clip) or _sprite.sprite_frames.get_frame_count(clip) == 0:
		return false

	_sprite.play(clip)
	_sprite.set_frame_and_progress(0, 0.0)
	_alinear_pies()
	return true


func _alinear_pies() -> void:
	var textura := _sprite.sprite_frames.get_frame_texture(_sprite.animation, _sprite.frame)
	if textura != null:
		_sprite.offset = Vector2(-textura.get_width() * 0.5, -textura.get_height())


func _terminar_clip() -> void:
	if _pose_final or _sprite.animation == clip_reposo:
		return
	if _sprite.animation == &"impulso" and _reproducir(clip_tirada):
		return
	_reproducir(clip_reposo)


func _hacia_rival() -> float:
	return -1.0 if lado_enemigo else 1.0
