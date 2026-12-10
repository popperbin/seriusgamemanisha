extends PixelVFX
## Recurso recogido: el objeto flota, se eleva y vuela en arco hasta `destino` (por ejemplo, la barra
## del HUD), donde estalla en chispas. Sin destino, estalla en el sitio. Un solo disparo.
## Port de «Pickup» (Sprite Fusion, MIT). Sprites y paletas propios: ración, agua y pieza.

## Posición global a la que vuela. Vector2.INF = estallar en el sitio.
@export var destino := Vector2.INF
@export_enum("racion", "agua", "pieza") var objeto := "racion"
## Segundos flotando antes de recogerse solo. Negativo = esperar a recoger().
@export var espera := 0.9

const ELEVAR := 0.1
const VOLAR := 0.34
const SOMBRA := Color("#0b0814")
# blanco, luz, claro, medio, oscuro, contorno
const PALETAS := {
	racion = ["#fffbe8", "#ffec92", "#d7a34d", "#b07a2e", "#6b4420", "#2a1a10"],
	agua = ["#ffffff", "#e0faff", "#7fd0e8", "#3a8bb0", "#1d4a6b", "#0e1e2e"],
	pieza = ["#ffffff", "#f3dcc0", "#c98a55", "#9a5a35", "#5a3420", "#221410"],
}
const SPRITES := {
	racion = [".ooooooo.", "ohlllllmo", "olwwwwwmo", "olmdddmmo", "olmmmmmmo", "olmdddmmo", "olmmmmmdo", "odddddddo", ".ooooooo."],
	agua = ["...ooo...", "...omo...", "..ollmo..", ".olhlmmo.", "olhllmmdo", "olllmmmdo", "ollmmmddo", ".odmmddo.", "..ooooo.."],
	pieza = ["...ooo...", ".oolmloo.", "olmmmmmdo", "omm...mdo", "olm...mdo", "omm...mdo", "olmmmmmdo", ".ooddmoo.", "...ooo..."],
}

var _c: Array = []
var _sprite: Array = []
var _tc := INF
var _t_pop := INF
var _pos := Vector2.ZERO
var _desde := Vector2.ZERO
var _estela: Array[Vector2] = []
var _chispas: Array[Dictionary] = []
var _motas: Array[Dictionary] = []
var _anillos: Array[Dictionary] = []
var _absorbidas := 0


func _iniciar() -> void:
	for h in PALETAS[objeto]:
		_c.append(Color(h))
	var clave := {w = _c[0], h = _c[1], l = _c[2], m = _c[3], d = _c[4], o = _c[5]}
	for fila in SPRITES[objeto]:
		var f := []
		for ch in fila:
			f.append(clave.get(ch))
		_sprite.append(f)


## Lanza la recogida (si espera < 0).
func recoger() -> void:
	if _tc == INF:
		_tc = t
		_desde = _pos
		if destino == Vector2.INF:
			_estallar()


func _objetivo() -> Vector2:
	return to_local(destino) if destino != Vector2.INF else Vector2.INF


func _estallar() -> void:
	_t_pop = t
	_anillos.append({p = _pos, t = t, r = 20.0})
	for i in 14:
		var a := i * TAU / 14 + rango(-0.2, 0.2)
		var v := rango(150, 300)
		_chispas.append({x = _pos.x, y = _pos.y, vx = cos(a) * v, vy = sin(a) * v - 40, vida = rango(0.75, 1.05), max = 1.05, tam = 2 if azar(0.4) else 1, c = _c[rng.randi_range(0, 2)], estela = []})


func _actualizar(dt: float) -> void:
	if _tc == INF and espera >= 0 and t >= espera:
		recoger()
	var obj := _objetivo()
	if _tc == INF:
		_pos = Vector2(0, sin(t * 3.4) * 3)
	elif _t_pop == INF and obj != Vector2.INF:
		var k := t - _tc
		if k < ELEVAR:
			_pos.y = _desde.y - 8 * sale_cubica(k / ELEVAR)
		else:
			var u := pow(clampf((k - ELEVAR) / VOLAR, 0, 1), 2.2)
			var s := _desde - Vector2(0, 8)
			var m := Vector2((s.x + obj.x) / 2, minf(s.y, obj.y) - maxf(40, s.distance_to(obj) * 0.35))
			_pos = s * (1 - u) * (1 - u) + m * 2 * (1 - u) * u + obj * u * u
			_estela.push_front(_pos)
			if _estela.size() > 7:
				_estela.pop_back()
			if u >= 1:
				_estallar()
	elif not _estela.is_empty():
		_estela.pop_back()
	for i in range(_chispas.size() - 1, -1, -1):
		var s := _chispas[i]
		var edad: float = s.max - s.vida
		s.estela.push_front(Vector2(s.x, s.y))
		if s.estela.size() > 5:
			s.estela.pop_back()
		s.vida -= dt
		if s.vida <= 0:
			_chispas.remove_at(i); continue
		if obj != Vector2.INF and edad > 0.12:
			var dx: float = obj.x - s.x
			var dy: float = obj.y - s.y
			var d := maxf(0.001, Vector2(dx, dy).length())
			var quiere := 380 + 900 * edad
			var k := minf(1.0, dt * (3 + 22 * edad))
			s.vx += (dx / d * quiere - s.vx) * k
			s.vy += (dy / d * quiere - s.vy) * k
			if d < 9:
				_chispas.remove_at(i)
				if _absorbidas % 3 == 0:
					_anillos.append({p = obj, t = t, r = 12.0})
				_absorbidas += 1
				for _j in 2:
					_motas.append({x = obj.x + rango(-10, 10), y = obj.y + rango(-14, 10), vx = rango(-12, 12), vy = -rango(30, 80), vida = rango(0.4, 0.8), max = 0.8, tam = 1 if azar(0.3) else 0, c = _c[rng.randi_range(1, 2)]})
				continue
		else:
			s.vx -= s.vx * 3 * dt
			s.vy -= s.vy * 3 * dt
			s.vy += 60 * dt
		s.x += s.vx * dt
		s.y += s.vy * dt
	for i in range(_motas.size() - 1, -1, -1):
		var m := _motas[i]
		m.vida -= dt
		if m.vida <= 0:
			_motas.remove_at(i); continue
		m.vx -= m.vx * 1.5 * dt
		m.x += m.vx * dt
		m.y += m.vy * dt
	for i in range(_anillos.size() - 1, -1, -1):
		if t - _anillos[i].t > 0.4:
			_anillos.remove_at(i)


func _pintar() -> void:
	var a := _pos / px
	var vivo := _t_pop == INF
	if vivo and _tc == INF:
		var rx: float = _sprite[0].size() / 2.0 + 1
		for x in range(floori(-rx), floori(rx) + 1):
			var al := 0.8 * (1 - pow(absf(x / rx), 2))
			punto(x, 10, SOMBRA, al)
			if absf(x) < rx * 0.6:
				punto(x, 11, SOMBRA, al * 0.6)
	for i in range(1, _estela.size()):
		linea(_estela[i - 1].x / px, _estela[i - 1].y / px, _estela[i].x / px, _estela[i].y / px, _c[2] if i < 3 else _c[3])
	if vivo:
		var volando := clampf((t - _tc - ELEVAR) / VOLAR, 0, 1) if _tc != INF else 0.0
		_blit(a, 1 - 0.25 * volando, 1 - 0.25 * volando, null)
		var gl := fmod(t + 0.4, 1.3) / 1.3
		if gl < 0.22:
			_estrella(a.x - 2, a.y - 2, roundi(2.5 * sin(gl / 0.22 * PI)), _c[0])
		brillo(a.x, a.y, 14 + 2 * sin(t * 4), _c[3], 0.45 + 0.4 * volando)
		brillo(a.x, a.y, 5, _c[0], 0.25)
	else:
		var k := t - _t_pop
		if k < 0.1:
			_blit(a, 1.5 if k < 0.05 else 0.7, 0.6 if k < 0.05 else 1.45, null if k < 0.05 else _c[0])
		if k < 0.08:
			disco(a.x, a.y, 7 * (1 - k / 0.08) + 1, _c[0])
		if k < 0.3:
			brillo(a.x, a.y, 30, _c[2], 0.9 * (1 - k / 0.3))
	for r in _anillos:
		var k: float = (t - r.t) / 0.4
		var p: Vector2 = r.p / px
		anillo(p.x, p.y, 2 + r.r / px * sale_cubica(k) * 2, maxf(1, 2 * (1 - k)), _c[0] if k < 0.3 else _c[2], 1.2 - k)
		brillo(p.x, p.y, 16, _c[2], 0.5 * (1 - k))
	for s in _chispas:
		var k: float = s.vida / s.max
		for i in range(1, s.estela.size()):
			punto(s.estela[i].x / px, s.estela[i].y / px, _c[2] if i < 2 else _c[3], 1 - i / 5.0)
		_estrella(s.x / px, s.y / px, roundi(s.tam * minf(1.0, k * 3)), s.c)
	for m in _motas:
		if m.vida / m.max * (0.6 + 0.4 * sin(m.vida * 30)) > 0.25:
			_estrella(m.x / px, m.y / px, m.tam, m.c)


func _blit(centro: Vector2, sx: float, sy: float, tinte) -> void:
	var h := _sprite.size()
	var w: int = _sprite[0].size()
	var hw := w * sx / 2
	var hh := h * sy / 2
	for y in range(floori(centro.y - hh), ceili(centro.y + hh) + 1):
		for x in range(floori(centro.x - hw), ceili(centro.x + hw) + 1):
			var u := floori((x + 0.5 - centro.x) / sx + w / 2.0)
			var v := floori((y + 0.5 - centro.y) / sy + h / 2.0)
			if u < 0 or v < 0 or u >= w or v >= h or _sprite[v][u] == null:
				continue
			fijar(x, y, tinte if tinte != null else _sprite[v][u])


func _estrella(x: float, y: float, brazo: int, c: Color) -> void:
	for d in range(1, brazo + 1):
		var cc := escalar(c, 0.8) if d == brazo and brazo > 1 else c
		fijar(x + d, y, cc); fijar(x - d, y, cc)
		fijar(x, y + d, cc); fijar(x, y - d, cc)
	fijar(x, y, BLANCO if brazo > 0 else c)
	brillo(x, y, 3 + brazo * 2.5, c, 0.4)


func _acabado() -> bool:
	return _t_pop != INF and t - _t_pop > 0.5 and _chispas.is_empty() and _motas.is_empty()
