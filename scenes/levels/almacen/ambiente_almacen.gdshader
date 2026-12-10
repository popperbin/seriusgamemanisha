shader_type canvas_item;
render_mode unshaded;

uniform float sombra_cabecera : hint_range(0.0, 0.6) = 0.43;
uniform float intensidad_lamparas : hint_range(0.0, 0.4) = 0.18;

float halo(vec2 posicion, vec2 centro) {
	vec2 distancia = (posicion - centro) * vec2(1.78, 1.0);
	return 1.0 - smoothstep(0.022, 0.165, length(distancia));
}

void fragment() {
	vec4 almacen = texture(TEXTURE, UV);
	float sombra = (1.0 - smoothstep(0.10, 0.47, UV.y)) * sombra_cabecera;
	float izquierda = halo(UV, vec2(0.267, 0.162)) * (0.87 + 0.13 * sin(TIME * 1.15));
	float derecha = halo(UV, vec2(0.720, 0.163)) * (0.87 + 0.13 * sin(TIME * 1.06 + 2.0));
	float luz = (izquierda + derecha) * intensidad_lamparas;
	vec2 pixel = floor(UV * vec2(320.0, 180.0));
	float grano = fract(sin(dot(pixel, vec2(12.9898, 78.233))) * 43758.5453) - 0.5;
	vec3 ambiente = almacen.rgb * (0.82 - sombra + luz);
	COLOR = vec4(ambiente + vec3(1.0, 0.7, 0.38) * luz * 0.08 + grano * 0.012, almacen.a);
}
