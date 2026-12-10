extends PixelVFX
## Destello de cuatro puntas con chispas alrededor (2,5 s). Para objetos interactivos,
## piezas encajadas del puzle o pareja de cartas acertada. Un solo disparo, centrado en el nodo.
## Port de «Sparkle» (Sprite Fusion, MIT).

@export var tamano := 19.0
@export var destellos := 11
@export var calidos := PackedColorArray([Color("#ffffff"), Color("#fffbe2"), Color("#fff0a6"), Color("#ffd862")])
@export var frios := PackedColorArray([Color("#ffffff"), Color("#dcfbff"), Color("#a6ecff"), Color("#62c8f4")])

var satelites: Array[Dictionary] = []
var motas: Array[Dictionary] = []


func _iniciar() -> void:
	for i in destellos:
		var a := rango(0, TAU)
		var d := rango(9, 32)
		satelites.append({x = cos(a) * d, y = sin(a) * d * 0.85, t0 = 0.1 + i * 0.17 + rango(0, 0.08), dur = rango(0.35, 0.6), l = rango(4, 8.5), giro = rango(-2, 2), frio = azar(0.35)})


func _actualizar(dt: float) -> void:
	if t < 2.3 and azar(0.35):
		var a := rango(0, TAU)
		var d := rango(4, 40)
		var v := rango(0.5, 0.9)
		var col: Color = calidos[1] if azar(0.5) else (frios[2] if azar(0.5) else BLANCO)
		motas.append({x = cos(a) * d * 2, y = sin(a) * d * 1.7, vx = rango(-10, 10), vy = rango(-14, 6), vida = v, max = v, c = col, tam = rango(0.4, 2.2), s = rng.randf() * 100})
	for i in range(motas.size() - 1, -1, -1):
		var p := motas[i]
		p.vida -= dt
		if p.vida <= 0:
			motas.remove_at(i); continue
		p.vx -= p.vx * 1.6 * dt
		p.vy -= p.vy * 1.6 * dt + 10 * dt
		p.x += p.vx * dt
		p.y += p.vy * dt


func _pintar() -> void:
	var crece := sale_atras(t / 0.25, 2)
	var se_va := 1 - suave(1.9, 2.5, t)
	var pulso := 1 + 0.35 * exp(-pow(t - 0.9, 2) / 0.01) + 0.3 * exp(-pow(t - 1.5, 2) / 0.01)
	_flare(0, 0, tamano * crece * se_va * pulso, t * 0.7, calidos[2], calidos[3])
	if crece * se_va > 0.1:
		brillo(0, 0, 34 * se_va, calidos[2], 0.35 * se_va)
	for s in satelites:
		var u: float = (t - s.t0) / s.dur
		if u > 0 and u < 1:
			_flare(s.x, s.y, s.l * pow(sin(u * PI), 0.7), s.giro * u + 0.4, frios[2] if s.frio else calidos[2], frios[3] if s.frio else calidos[3])
	for i in 26:
		var fr := floori(t * 12) + i * 3
		if hash01(fr, i) >= 0.3 * se_va:
			continue
		var a := hash01(i, 1) * TAU
		var d := 6 + hash01(i, 2) * 40
		punto(cos(a) * d, sin(a) * d * 0.8, BLANCO if hash01(fr, 5) < 0.5 else calidos[1])
	for p in motas:
		_mota(p)


func _flare(x: float, y: float, l: float, ang: float, c1: Color, c2: Color) -> void:
	if l < 0.8:
		return
	for i in 8:
		var diag := i % 2 == 1
		var an := ang + i * TAU / 8
		var largo := l * 0.42 if diag else l
		var d := 0.0
		while d <= largo:
			var u := d / largo
			var c := (c1 if u < 0.5 else c2) if diag else (BLANCO if u < 0.3 else (c1 if u < 0.65 else c2))
			punto(x + cos(an) * d, y + sin(an) * d, c, 1.0 if u < 0.7 else 1 - (u - 0.7) / 0.35)
			if not diag and u < 0.22 and l > 4:
				punto(x + cos(an) * d - sin(an), y + sin(an) * d + cos(an), c1)
				punto(x + cos(an) * d + sin(an), y + sin(an) * d - cos(an), c1)
			d += 0.5
	fijar(x, y, BLANCO)
	brillo(x, y, 4 + l * 1.4, c1, 0.5)
	brillo(x, y, 2 + l * 0.5, BLANCO, 0.4)


func _mota(p: Dictionary) -> void:
	var k: float = p.vida / p.max
	var ax: float = p.x / px
	var ay: float = p.y / px
	var tw := 0.6 + 0.4 * sin(t * (8 + fmod(p.s, 5.0)) + p.s)
	if p.tam < 1:
		if tw * k > 0.25:
			fijar(ax, ay, BLANCO if tw > 0.8 else p.c)
		brillo(ax, ay, 3, p.c, 0.4 * k * tw)
		return
	var brazo := maxi(1, roundi(p.tam * tw * minf(1.0, k * 3)))
	var punta := escalar(p.c, 0.75)
	for d in range(1, brazo + 1):
		var cc: Color = punta if d == brazo and brazo > 1 else p.c
		fijar(ax + d, ay, cc); fijar(ax - d, ay, cc)
		fijar(ax, ay + d, cc); fijar(ax, ay - d, cc)
	fijar(ax, ay, BLANCO)
	brillo(ax, ay, 3 + brazo * 2, p.c, 0.5 * k * tw)


func _acabado() -> bool:
	return t > 2.5 and motas.is_empty()
