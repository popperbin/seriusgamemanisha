shader_type canvas_item;
// Niebla baja en bancos tramados que derivan con el viento y «respiran» por arriba.
// Port de «Fog» (Sprite Fusion Pixel Art VFX, MIT, Copyright (c) 2026 Hugo Duprez).
// El original pinta píxel a píxel en CPU; aquí va en GPU para no cargar GDScript.

uniform vec2 tamano = vec2(1280.0, 180.0); // lo fija niebla.gd con el tamaño del nodo
uniform float px = 2.0;
uniform float densidad = 1.0;
uniform float viento = 22.0;
uniform int bancos : hint_range(1, 4) = 3;
uniform vec3 tono0 : source_color = vec3(0.231, 0.247, 0.388); // #3b3f63
uniform vec3 tono1 : source_color = vec3(0.353, 0.380, 0.522); // #5a6185
uniform vec3 tono2 : source_color = vec3(0.514, 0.537, 0.659); // #8389a8
uniform float semilla = 1.0;
uniform float nivel : hint_range(0.0, 1.0) = 1.0; // para apagarla con un fundido

const float T0 = 0.3;
const float T1 = 0.52;
const float T2 = 0.74;
const float BW = 0.07;
const float BAYER[16] = {0., 8., 2., 10., 12., 4., 14., 6., 3., 11., 1., 9., 15., 7., 13., 5.};

float h(vec2 c) { return fract(sin(dot(c, vec2(127.1, 311.7)) + semilla * 31.0) * 43758.5453); }

float vruido(vec2 p) {
	vec2 i = floor(p), f = fract(p), u = f * f * (3.0 - 2.0 * f);
	return mix(mix(h(i), h(i + vec2(1, 0)), u.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), u.x), u.y);
}

// Mismas cuatro octavas que bake(): celdas de 64, 32, 16 y 8 puntos.
float campo(vec2 p) {
	float a = 0.5, s = 0.0, tot = 0.0, f = 1.0 / 64.0;
	for (int o = 0; o < 4; o++) { s += vruido(p * f + float(o) * 17.0) * a; tot += a; a *= 0.5; f *= 2.0; }
	return s / tot;
}

float grosor(float p, float n) { return (p * 0.72 + (clamp((n - 0.5) * 2.6 + 0.5, 0.0, 1.0) - 0.5) * 0.95) * (0.6 + 0.5 * densidad); }

// Índice de tono 0..2 con tramado, o -1 si no hay niebla.
int tono(float f, float b) {
	if (f > T2 + BW || (f > T2 && (f - T2) / BW > b)) return 2;
	if (f > T1 + BW || (f > T1 && (f - T1) / BW > b)) return 1;
	if (f > T0 + BW || (f > T0 && (f - T0) / BW > b)) return 0;
	return -1;
}

void fragment() {
	vec2 q = floor(UV * tamano / px);
	float x = q.x, y = q.y;
	float X1 = tamano.x / px, BOT = tamano.y / px * 0.83, H = BOT;
	float b = (BAYER[int(mod(y, 4.0)) * 4 + int(mod(x, 4.0))] + 0.5) / 16.0;
	float borde = smoothstep(0.0, 40.0, x) * (1.0 - smoothstep(X1 - 40.0, X1, x));
	vec3 rgb = vec3(0.0);
	float alfa = 0.0;
	for (int i = 0; i < bancos; i++) {
		float d = bancos == 1 ? 0.5 : float(i) / float(bancos - 1);
		float top = BOT - H * (1.0 - 0.62 * d), base = top + (BOT - top) * 0.8, bottom = BOT + H * (0.03 + 0.16 * d);
		float sx = 0.3 + 0.25 * d, sy = 1.5 + 0.8 * d;
		float deriva = TIME * viento * (0.4 + 0.8 * d) / px, rizo = TIME * (0.6 + 0.5 * d);
		float a = (0.2 + 0.16 * d) * densidad * nivel, off = float(i) * 97.3;
		float p = smoothstep(top, base, y) * (1.0 - smoothstep(bottom - 3.0, bottom + 1.0, y));
		if (p <= 0.02 || borde <= 0.02 || a <= 0.01) continue;
		float pu = smoothstep(top, base, y - 2.0) * (1.0 - smoothstep(bottom - 3.0, bottom + 1.0, y - 2.0));
		float wu = campo(vec2(x * 0.35 + rizo * 9.0 + off, y * 0.6 - rizo * 3.0)) - 0.5;
		float resp = 2.4 * sin(TIME * 0.35 + x * 0.013 + float(i) * 1.7);
		float u = x * sx - deriva + wu * 30.0 + off;
		float f = grosor(p, campo(vec2(u, (y + resp) * sy + wu * 12.0))) * borde;
		int c = tono(f, b);
		if (c < 0) continue;
		vec3 col = c == 2 ? tono2 : (c == 1 ? tono1 : tono0);
		float k = a * (0.6 + 0.2 * float(c));
		// Cresta clara donde el banco se acaba dos puntos más arriba.
		if (c >= 1 && grosor(pu, campo(vec2(u, (y - 2.0 + resp) * sy + wu * 12.0))) * borde < (c == 2 ? T2 : T1) - 0.03) {
			col = mix(tono2, vec3(1.0), 0.14 + 0.12 * d);
			k = a * (0.95 + 0.15 * float(c));
		}
		rgb = col * k + rgb * (1.0 - k);
		alfa = k + alfa * (1.0 - k);
	}
	COLOR = vec4(rgb / max(alfa, 1e-4), alfa);
}
