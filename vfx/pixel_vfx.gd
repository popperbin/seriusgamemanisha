class_name PixelVFX
extends Node2D
## Base de los efectos pixel art de MATNICHAN.
## Adaptado de Sprite Fusion Pixel Art VFX (MIT, Copyright (c) 2026 Hugo Duprez),
## https://www.spritefusion.com/pixel-art-vfx — ver vfx/LICENCIA-spritefusion.txt.
##
## Las coordenadas de los efectos van en píxeles de pantalla a 1280×720, como el original.
## Cada «punto» del efecto mide `px` píxeles. Para otra resolución, escala el nodo.
## Los efectos solo dibujan: no tocan la lógica del juego.

signal terminado

@export var px := 2
@export var semilla := 1
## Los efectos de un solo disparo se borran solos al acabar.
@export var auto_liberar := true
## Segundos simulados al aparecer, para que un ambiente no empiece vacío.
@export var precalentar := 0.0

const BAYER := [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
const BLANCO := Color.WHITE

var t := 0.0
var rng := RandomNumberGenerator.new()
var detenido := false

var _luces: Array = []
var _capa_luz: Node2D
static var _tex_luz: GradientTexture2D


func _ready() -> void:
	rng.seed = semilla
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_capa_luz = Node2D.new()
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_capa_luz.material = mat
	_capa_luz.draw.connect(_pintar_luces)
	add_child(_capa_luz)
	_iniciar()
	for _i in roundi(precalentar * 30):
		t += 1.0 / 30
		_actualizar(1.0 / 30)


func _process(dt: float) -> void:
	t += dt
	_actualizar(dt)
	if _acabado():
		set_process(false)
		terminado.emit()
		if auto_liberar:
			queue_free()
		return
	queue_redraw()
	_capa_luz.queue_redraw()


func _draw() -> void:
	_luces.clear()
	_pintar()


## Deja de generar partículas; el efecto termina cuando las vivas se apagan.
func detener() -> void:
	detenido = true


# --- Para sobrescribir en cada efecto ---
func _iniciar() -> void: pass
func _actualizar(_dt: float) -> void: pass
func _pintar() -> void: pass
func _acabado() -> bool: return false


# --- Dibujo en la rejilla de puntos (x, y en puntos, no en píxeles) ---
func fijar(x: float, y: float, c: Color) -> void:
	draw_rect(Rect2(floorf(x) * px, floorf(y) * px, px, px), c)


## Punto con transparencia por tramado Bayer 4×4, como el original.
func punto(x: float, y: float, c: Color, a := 1.0) -> void:
	var ix := int(floorf(x))
	var iy := int(floorf(y))
	if a >= 1.0 or a > bayer(ix, iy):
		draw_rect(Rect2(ix * px, iy * px, px, px), c)


func bayer(x: int, y: int) -> float:
	return (BAYER[((y & 3) << 2) | (x & 3)] + 0.5) / 16.0


func linea(x0: float, y0: float, x1: float, y1: float, c: Color) -> void:
	var ax := int(roundf(x0)); var ay := int(roundf(y0))
	var bx := int(roundf(x1)); var by := int(roundf(y1))
	var dx := absi(bx - ax); var dy := -absi(by - ay)
	var sx := 1 if ax < bx else -1; var sy := 1 if ay < by else -1
	var err := dx + dy
	for _n in 512:
		fijar(ax, ay, c)
		if ax == bx and ay == by:
			break
		var e2 := 2 * err
		if e2 >= dy:
			err += dy; ax += sx
		if e2 <= dx:
			err += dx; ay += sy


func disco(cx: float, cy: float, r: float, c: Color) -> void:
	if r <= 0.5:
		fijar(roundf(cx), roundf(cy), c)
		return
	for y in range(floori(cy - r), ceili(cy + r) + 1):
		var dy := y + 0.5 - cy
		for x in range(floori(cx - r), ceili(cx + r) + 1):
			var dx := x + 0.5 - cx
			if dx * dx + dy * dy <= r * r:
				fijar(x, y, c)


func anillo(cx: float, cy: float, r: float, grosor: float, c: Color, a := 1.0) -> void:
	var ro := r + grosor * 0.5
	var ri := maxf(0.0, r - grosor * 0.5)
	for y in range(floori(cy - ro), ceili(cy + ro) + 1):
		var dy := y + 0.5 - cy
		for x in range(floori(cx - ro), ceili(cx + ro) + 1):
			var dx := x + 0.5 - cx
			var d2 := dx * dx + dy * dy
			if d2 <= ro * ro and d2 >= ri * ri and (a >= 1.0 or a > bayer(x, y)):
				fijar(x, y, c)


## Resplandor aditivo (la capa «light» del original). r en puntos.
func brillo(x: float, y: float, r: float, c: Color, k: float) -> void:
	if r >= 1.0 and k > 0.01:
		_luces.append([Vector2(x, y) * px, r * px, Color(c, minf(k, 1.0))])


func _pintar_luces() -> void:
	if _tex_luz == null:
		_tex_luz = _crear_tex_luz()
	for l in _luces:
		var r: float = l[1]
		_capa_luz.draw_texture_rect(_tex_luz, Rect2(l[0] - Vector2(r, r), Vector2(r, r) * 2.0), false, l[2])


static func _crear_tex_luz() -> GradientTexture2D:
	# Caída (1 - d)^2 del original, en 32 px con filtro nearest para que se vea pixelada.
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.25, 0.5, 0.75, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.56), Color(1, 1, 1, 0.25), Color(1, 1, 1, 0.06), Color(1, 1, 1, 0)])
	var tex := GradientTexture2D.new()
	tex.gradient = g
	tex.width = 32
	tex.height = 32
	tex.fill = GradientTexture2D.FILL_RADIAL
	tex.fill_from = Vector2(0.5, 0.5)
	tex.fill_to = Vector2(1.0, 0.5)
	return tex


# --- Utilidades numéricas del original ---
func azar(p: float) -> bool:
	return rng.randf() < p


func rango(a: float, b: float) -> float:
	return rng.randf_range(a, b)


static func hash01(n: int, k := 0) -> float:
	return float(((n + 1 + k * 7919) * 2654435761) & 0xFFFFFFFF) / 4294967296.0


## Ruido de valor 1D en [-1, 1].
static func ruido(x: float, k := 0) -> float:
	var i := floori(x)
	var f := x - i
	var u := f * f * (3.0 - 2.0 * f)
	return hash01(i, k) * 2.0 - 1.0 + (hash01(i + 1, k) - hash01(i, k)) * 2.0 * u


static func suave(a: float, b: float, x: float) -> float:
	return smoothstep(a, b, x)


static func sale_cubica(x: float) -> float:
	return 1.0 - pow(1.0 - clampf(x, 0.0, 1.0), 3.0)


static func sale_atras(x: float, s := 1.7) -> float:
	var u := clampf(x, 0.0, 1.0) - 1.0
	return 1.0 + (s + 1.0) * u * u * u + s * u * u


static func escalar(c: Color, k: float) -> Color:
	return Color(minf(1.0, c.r * k), minf(1.0, c.g * k), minf(1.0, c.b * k), c.a)
