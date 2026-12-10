extends PixelVFX
## Golpe: estrella que se rompe en esquirlas, onda, chispas calientes y destello (0,2 s).
## Para los golpes del combate de tablero contra el mutante. Un solo disparo, centrado en el nodo.
## Port de «Impact», variante «hit» en el aire (Sprite Fusion, MIT). Sin rebote ni superficie.

## Dirección del golpe en radianes (0 = hacia la derecha).
@export var angulo := 0.2
@export var tamano := 1.0
## Rampa de color de blanco a rojo. Cambiarla a verdes para golpes del mutante, por ejemplo.
@export var rampa := PackedColorArray([Color("#ffffff"), Color("#fff3a6"), Color("#ffe26b"), Color("#ff8a2a"), Color("#f2561d"), Color("#c9281f")])

var _puntas: Array[Dictionary] = []
var _esquirlas: Array[Dictionary] = []
var _chispas: Array[Dictionary] = []


func _iniciar() -> void:
	var s := tamano
	for i in 8:
		var a := angulo + i * TAU / 8 + rango(-0.18, 0.18)
		var cb := cos(a - angulo)
		var largo := (7 + rango(0, 3)) * s * (1 + 1.8 * pow(maxf(0, cb), 3) + 0.6 * pow(maxf(0, -cb), 3))
		_puntas.append({a = a, l = largo, w = (1.5 + rango(0, 0.6)) * s})
	var orden := _puntas.duplicate()
	orden.sort_custom(func(p, q): return p.l > q.l)
	for p in orden.slice(0, 4):
		_esquirlas.append({a = p.a + rango(-0.15, 0.15), r = p.l * 0.8, v = p.l * rango(5, 8), arco = rango(0.35, 0.6)})
	for _i in roundi(6 + 12 * s):
		var atras := azar(0.2)
		var a := (angulo + PI if atras else angulo) + rango(-1, 1) * 0.6
		var v := rango(260, 900) * (0.6 + 0.4 * s)
		var vida := rango(0.1, 0.3)
		_chispas.append({x = 0.0, y = 0.0, vx = cos(a) * v, vy = sin(a) * v - 60, vida = vida, max = vida})


func _actualizar(dt: float) -> void:
	for i in range(_chispas.size() - 1, -1, -1):
		var p := _chispas[i]
		p.vida -= dt
		if p.vida <= 0:
			_chispas.remove_at(i); continue
		p.vy += 1900 * 0.45 * dt
		p.vx -= p.vx * 2.2 * dt
		p.vy -= p.vy * 2.2 * dt
		p.x += p.vx * dt
		p.y += p.vy * dt


func _pintar() -> void:
	var c := rampa
	var f := maxi(1, ceili(t * 60 - 1e-6))
	if f == 1:
		_estrella(1.0, 1.0, c[0], c[1], c[2], c[4])
	elif f == 2:
		_estrella(1.25, 0.55, c[1], c[2], c[3], c[4])
	if f >= 3 and t < 0.13:
		var k := (t - 2 / 60.0) / (0.13 - 2 / 60.0)
		for s in _esquirlas:
			_creciente(s.a, s.r + s.v * (t - 2 / 60.0), s.arco * (1 - 0.4 * k), c[2] if k < 0.4 else (c[3] if k < 0.7 else c[4]), 1 - k)
	if f >= 3 and t < 0.2:
		var k := (t - 2 / 60.0) / (0.2 - 2 / 60.0)
		var r := (8 + 12 * (1 - pow(1 - k, 3))) * tamano
		anillo(0, 0, r, maxf(1, 2 * (1 - k) * tamano), c[1] if k < 0.3 else (c[2] if k < 0.6 else c[3]), 1.15 - k)
	for p in _chispas:
		var k: float = p.vida / p.max
		var caliente: Color = c[1] if k > 0.6 else (c[2] if k > 0.3 else c[3])
		var v := maxf(0.001, Vector2(p.vx, p.vy).length())
		var ux: float = p.vx / v
		var uy: float = p.vy / v
		var l := minf(9.0, 1 + v * 0.011)
		var ax: float = p.x / px
		var ay: float = p.y / px
		linea(ax - ux * l, ay - uy * l, ax - ux * l * 0.4, ay - uy * l * 0.4, caliente if k > 0.5 else c[4])
		linea(ax - ux * l * 0.45, ay - uy * l * 0.45, ax, ay, caliente)
		brillo(ax, ay, 3, caliente, 0.45 * k)
	var pop := exp(-t / 0.05)
	if pop > 0.02:
		brillo(0, 0, 22 * tamano + 6, c[3], 0.9 * pop)
		brillo(0, 0, 8 * tamano + 2, c[0], 0.7 * pop)


func _estrella(esc: float, grosor: float, nucleo: Color, cuerpo: Color, interior: Color, borde: Color) -> void:
	for pasada in 3:
		for s in _puntas:
			var ca := cos(s.a)
			var sa := sin(s.a)
			var l: float = s.l * esc
			var d := 0.0
			while d <= l:
				if pasada == 2 and d > l * 0.55:
					break
				var hw0: float = s.w * grosor * (1 - d / l) * minf(1.0, 0.5 + d / 3)
				var hw: float = hw0 + 0.8 if pasada == 0 else (hw0 if pasada == 1 else hw0 * 0.45)
				var col := borde if pasada == 0 else ((interior if d < l * 0.35 else cuerpo) if pasada == 1 else nucleo)
				var o := -hw
				while o <= hw:
					fijar(ca * d - sa * o, sa * d + ca * o, col)
					o += 0.5
				d += 0.5
	var r := 2.4 * tamano * esc * sqrt(grosor)
	disco(0, 0, r + 0.8, interior)
	disco(0, 0, r, nucleo)


func _creciente(a: float, r: float, arco: float, col: Color, k: float) -> void:
	var n := ceili(r * arco * 2.2)
	for j in n + 1:
		var u := float(j) / n - 0.5
		var th := a + u * arco
		var w := 1.4 * (1 - absf(u) * 2)
		var o := -w * 0.5
		while o <= w * 0.5 + 0.01:
			punto(cos(th) * (r + o), sin(th) * (r + o), col, k)
			o += 0.5


func _acabado() -> bool:
	return t > 0.2 and _chispas.is_empty()
