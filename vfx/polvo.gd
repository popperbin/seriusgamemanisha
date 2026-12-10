extends PixelVFX
## Motas de polvo flotando en la luz de una lámpara. Bucle continuo para interiores del búnker.
## El nodo marca la esquina superior izquierda del área.
## Port de las luciérnagas lejanas de «Fireflies» (Sprite Fusion, MIT), sin hierba y en tonos de polvo.

@export var area := Vector2(680, 370)
@export var densidad := 1.0
## Ámbar para el almacén; verde para el laboratorio; rojo para contención.
@export var color_luz := Color("#d7a34d")
@export var color_mota := Color("#f1e3c2")

var motas: Array[Dictionary] = []


func _actualizar(dt: float) -> void:
	if not detenido and azar(0.12 * densidad):
		var v := rango(4, 8)
		motas.append({x = rango(0, area.x), y = area.y - rango(12, area.y), vx = rango(-20, 20), vy = rango(-15, 15), vida = v, max = v, s = rng.randf() * 100})
	for i in range(motas.size() - 1, -1, -1):
		var p := motas[i]
		p.vida -= dt
		if p.vida <= 0:
			motas.remove_at(i); continue
		# Más lento que la luciérnaga original: el polvo deriva, no vuela.
		var a: float = p.s * 0.63 + t * (0.35 + fmod(p.s, 1.0) * 0.45)
		var k := minf(1.0, dt * 1.5)
		p.vx += (cos(a) * 18 - p.vx) * k
		p.vy += (sin(a * 1.3) * 12 + 3 - p.vy) * k
		p.x += p.vx * dt
		p.y += p.vy * dt


func _pintar() -> void:
	for p in motas:
		var k: float = p.vida / p.max
		var destello := maxf(0.0, sin(t * (1.2 + fmod(p.s, 3.0) * 0.5) + p.s)) * 0.6 + 0.4
		var a := minf(1.0, (1 - k) * 6) * minf(1.0, k * 4) * destello
		if a < 0.08:
			continue
		punto(p.x / px, p.y / px, color_mota if a > 0.5 else color_luz, a + 0.3)
		brillo(p.x / px, p.y / px, 5, color_luz, 0.3 * a)


func _acabado() -> bool:
	return detenido and motas.is_empty()
