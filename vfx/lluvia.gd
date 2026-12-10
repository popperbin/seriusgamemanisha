extends PixelVFX
## Lluvia inclinada en tres profundidades, salpicaduras, gotas que rebotan y bruma a ras de suelo.
## Bucle continuo para el mapa exterior. El nodo marca la esquina superior izquierda; el suelo es area.y.
## Port de «Rain» (Sprite Fusion, MIT).

@export var area := Vector2(680, 370)
@export var densidad := 1.0
@export var inclinacion := -0.22

const LEJOS := Color("#38446e"); const LEJOS_C := Color("#56659a")
const MEDIO := Color("#5f74ab"); const MEDIO_C := Color("#9ab0e0")
const CERCA := Color("#6f86bd"); const CERCA_C := Color("#d6e5ff")
const BRUMA := Color("#4b5a8c")
const VELOCIDAD := [760.0, 1050.0, 1450.0]
const LARGO := [3.0, 6.0, 12.0]
const CUERPO := [LEJOS, MEDIO, CERCA]
const CABEZA := [LEJOS_C, MEDIO_C, CERCA_C]

var gotas: Array[Dictionary] = []
var salpicaduras: Array[Dictionary] = []
var trozos: Array[Dictionary] = []
var ux := 0.0
var uy := 1.0


func _iniciar() -> void:
	var largo := Vector2(inclinacion, 1).length()
	ux = inclinacion / largo
	uy = 1.0 / largo
	for capa in 3:
		for _i in roundi([230, 120, 34][capa] * densidad):
			var g := {capa = capa}
			_reiniciar(g, false)
			gotas.append(g)


func _reiniciar(g: Dictionary, arriba: bool) -> void:
	g.x = rango(0, area.x + 180)
	g.y = -rango(0, 200) if arriba else rango(-200, area.y)
	g.v = VELOCIDAD[g.capa] * rango(0.9, 1.1)
	g.tope = area.y - rango(10, 140)


func _otra_vez(i: int) -> void:
	if detenido:
		gotas.remove_at(i)
	else:
		_reiniciar(gotas[i], true)


func _actualizar(dt: float) -> void:
	for i in range(gotas.size() - 1, -1, -1):
		var g := gotas[i]
		g.x += ux * g.v * dt
		g.y += uy * g.v * dt
		if g.capa == 0 and g.y > g.tope:
			_otra_vez(i)
		elif g.y >= area.y:
			if g.x > -40 and g.x < area.x + 40:
				if g.capa == 2 or azar(0.6):
					salpicaduras.append({x = g.x, t = t})
				for _k in (3 if g.capa == 2 else rng.randi_range(0, 2)):
					trozos.append({x = g.x, y = area.y - 1, vx = rango(-90, 70), vy = -rango(110, 230), vida = rango(0.18, 0.32)})
			_otra_vez(i)
	for i in range(trozos.size() - 1, -1, -1):
		var b := trozos[i]
		b.vida -= dt
		if b.vida <= 0 or b.y > area.y:
			trozos.remove_at(i); continue
		b.vy += 1900 * dt
		b.x += b.vx * dt
		b.y += b.vy * dt
	for i in range(salpicaduras.size() - 1, -1, -1):
		if t - salpicaduras[i].t > 0.4:
			salpicaduras.remove_at(i)


func _pintar() -> void:
	_capa(0)
	_capa(1)
	var suelo := roundi(area.y / px)
	for x in range(-30, ceili(area.x / px) + 30):
		var m := (ruido(x * 0.06 + t * 0.5, 3) + ruido(x * 0.15 - t * 0.8, 4) * 0.5 + 1) / 2.5
		if hash01(x, floori(t * 8)) < 0.04:
			fijar(x, suelo, MEDIO_C)
		for r in 9:
			punto(x, suelo - r, BRUMA, m * 0.32 * (1 - r / 9.0))
	for s in salpicaduras:
		var u: float = (t - s.t) / 0.4
		var rx := 1 + 5 * sqrt(u)
		_salpicadura(s.x / px, suelo, rx, rx * 0.25, MEDIO_C if u < 0.3 else MEDIO, 1 - u)
	for b in trozos:
		punto(b.x / px, b.y / px, CERCA_C)
	_capa(2)


func _capa(capa: int) -> void:
	var l: float = LARGO[capa]
	for g in gotas:
		if g.capa != capa:
			continue
		var x: float = g.x / px
		var y: float = g.y / px
		linea(x - ux * l, y - uy * l, x - ux * l * 0.4, y - uy * l * 0.4, CUERPO[capa])
		linea(x - ux * l * 0.4, y - uy * l * 0.4, x, y, CABEZA[capa])


func _salpicadura(cx: float, cy: float, rx: float, ry: float, c: Color, a: float) -> void:
	var n := ceili(maxf(rx, ry) * TAU * 1.3)
	for j in n:
		var ang := j * TAU / n
		if sin(ang) < -0.2:
			continue
		for o in [-0.5, 0.0, 0.5]:
			punto(cx + cos(ang) * (rx + o), cy + sin(ang) * (ry + o * (ry / maxf(1.0, rx))), c, a)


func _acabado() -> bool:
	return detenido and gotas.is_empty() and trozos.is_empty()
