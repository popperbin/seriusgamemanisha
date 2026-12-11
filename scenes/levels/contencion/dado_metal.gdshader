shader_type canvas_item;
render_mode unshaded;

uniform vec4 luz : source_color = vec4(0.66, 0.78, 0.46, 1.0);
uniform vec2 cuadricula = vec2(2.0, 6.0);
uniform vec2 celda = vec2(0.0);
uniform vec2 desplazamiento = vec2(0.0);
uniform float intensidad : hint_range(0.0, 1.0) = 1.0;
uniform float barrido : hint_range(0.0, 1.0) = 1.0;

void vertex() {
	VERTEX += desplazamiento;
}

void fragment() {
	vec2 pixel = floor(UV * 32.0);
	vec2 uv = (pixel + 0.5) / 32.0;
	vec4 muestra = texture(TEXTURE, (celda + uv) / cuadricula);
	float base = muestra.r;
	float desgaste = fract(sin(dot(pixel, vec2(17.3, 51.7))) * 43758.5);
	float material = base * (0.85 + 0.13 * (1.0 - uv.y) + 0.035 * desgaste);
	vec3 acero = mix(vec3(0.88, 0.83, 0.70), luz.rgb, 0.27);
	vec3 color = mix(vec3(0.043, 0.039, 0.033), acero, material);
	float diagonal = uv.x + uv.y * 0.55;
	float destello = 1.0 - smoothstep(0.012, 0.17, abs(diagonal - mix(-0.18, 1.74, barrido)));
	color += (luz.rgb * 0.42 + vec3(0.22)) * destello * base;
	float grosor = step(5.5, cuadricula.y);
	vec2 uv_canto = max(uv - vec2(1.0, 2.0) * grosor / 32.0, vec2(0.5 / 32.0));
	float canto = texture(TEXTURE, (celda + uv_canto) / cuadricula).a * (1.0 - muestra.a);
	float opacidad = muestra.a + canto;
	vec3 acero_en_sombra = mix(vec3(0.17, 0.15, 0.11), luz.rgb, 0.31);
	COLOR = vec4(mix(acero_en_sombra, color, muestra.a / max(opacidad, 0.001)), opacidad * intensidad);
}
