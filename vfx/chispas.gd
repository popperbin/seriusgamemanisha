extends PixelVFX
## Chispas, brasas y ceniza que suben de un foco caliente: caldera, horno o cuadro eléctrico roto.
## Bucle continuo. El nodo marca la esquina superior izquierda del área; el foco está en el borde inferior.
## Port de «Embers» (Sprite Fusion, MIT).

@export var area := Vector2(680, 420)
@export var densidad := 1.0
## Resplandor rojizo en la base.
@export var calor := true

const CALIENTE := Color("#fff3a6")
const AMARILLO := Color("#ffe26b")
const NARANJA := Color("#ff8a2a")
const NARANJA_OSCURO := Color("#f2561d")
const ROJO := Color("#c9281f")
const OSCURO := [Color("#c9281f"), Color("#8a1f17"), Color("#4f1a13")]
const CENIZA := [Color("#5a5160"), Color("#3a3442")]
const CALOR := Color("#ff7832")

var chispas: Array[Dictionary] = []
var brasas: Array[Dictionary] = []


func _actualizar(dt: float) -> void:
	var fondo := area.y
	if not detenido:
		for _i in 2:
			if azar(0.8 * densidad):
				var v := rango(2.2, 4.2)
				chispas.append({x = rango(-40, area.x + 40), y = rango(fondo - 10, fondo + 40), vx = rango(-40, 40), vy = -rango(90, 240), vida = v, max = v, s = rng.randf() * 100})
		if azar(0.22 * densidad):
			_brasa(rango(-20, 20), -rango(50, 110), rango(3.5, 6), 2 if azar(0.3) else 1, false)
		if azar(0.05 * densidad):
			_brasa(rango(-20, 20), -rango(30, 60), rango(5, 7), 1, true)
	for i in range(brasas.size() - 1, -1, -1):
		var c := brasas[i]
		c.vida -= dt
		if c.vida <= 0:
			brasas.remove_at(i); continue
		c.vx += ruido(t * 0.9 + c.s, 1) * 60 * dt
		c.vx -= c.vx * 0.8 * dt
		c.x += c.vx * dt + sin(t * 2 + c.s) * 10 * dt
		c.y += c.vy * dt
	for i in range(chispas.size() - 1, -1, -1):
		var p := chispas[i]
		p.vida -= dt
		if p.vida <= 0:
			chispas.remove_at(i); continue
		p.vy += (-60 + sin(t * 3 + p.s) * 40) * dt
		p.vx += cos(t * 2.3 + p.s) * 90 * dt
		p.vx -= p.vx * 1.6 * dt
		p.vy -= p.vy * 1.6 * dt
		p.x += p.vx * dt
		p.y += p.vy * dt


func _brasa(vx: float, vy: float, vida: float, tam: int, ceniza: bool) -> void:
	brasas.append({x = rango(0, area.x), y = area.y + 10, vx = vx, vy = vy, vida = vida, max = vida, tam = tam, s = rng.randf() * 100, ceniza = ceniza})


func _pintar() -> void:
	if calor:
		var y1 := area.y / px
		var apagado := minf(1.0, chispas.size() / 60.0) if detenido else 1.0
		for x in range(-30, ceili(area.x / px) + 30):
			var h := (0.7 + 0.3 * ruido(x * 0.02 + t * 0.6, 7)) * apagado
			for r in 22:
				punto(x, y1 - 1 - r, OSCURO[0 if r < 4 else (1 if r < 10 else 2)], 0.6 * h * (1 - r / 22.0))
			if x % 24 == 0:
				brillo(x, y1 + 6, 80, CALOR, 0.26 * h)
	for c in brasas:
		var k: float = c.vida / c.max
		var x: float = c.x / px
		var y: float = c.y / px
		var a := minf(1.0, k * 3) * minf(1.0, (1 - k) * 8)
		if c.ceniza:
			punto(x, y, CENIZA[0], a)
			punto(x + (1 if sin(t * 3 + c.s) > 0 else 0), y + 1, CENIZA[1], a)
			continue
		var fl := 0.65 + 0.35 * ruido(t * 9 + c.s, 2)
		var caliente := k * fl
		var nucleo := CALIENTE if caliente > 0.55 else (AMARILLO if caliente > 0.35 else NARANJA)
		var borde := NARANJA if caliente > 0.45 else NARANJA_OSCURO
		if c.tam == 2:
			punto(x - 1, y, borde, a); punto(x + 1, y, borde, a)
			punto(x, y - 1, borde, a); punto(x, y + 1, borde, a)
			punto(x, y, nucleo, a)
			brillo(x, y, 9, NARANJA, 0.45 * a * fl)
		else:
			punto(x, y, nucleo, a)
			punto(x, y + 1, borde, a * 0.6)
			brillo(x, y, 5, NARANJA, 0.35 * a * fl)
	for p in chispas:
		var k: float = p.vida / p.max
		var col := ROJO
		if k > 0.5:
			col = AMARILLO if sin(t * 22 + p.s * 3) > -0.2 else NARANJA
		elif k > 0.2:
			col = NARANJA
		fijar(p.x / px, p.y / px, col)
		brillo(p.x / px, p.y / px, 3, col, 0.3 * k)


func _acabado() -> bool:
	return detenido and chispas.is_empty() and brasas.is_empty()
