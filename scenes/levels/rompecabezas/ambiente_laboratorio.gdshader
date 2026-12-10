shader_type canvas_item;
render_mode unshaded;

uniform float intensidad_terminal : hint_range(0.0, 0.4) = 0.17;

void fragment() {
	vec4 sala = texture(TEXTURE, UV);
	vec2 distancia = (UV - vec2(0.584, 0.375)) * vec2(1.78, 1.0);
	float halo = 1.0 - smoothstep(0.025, 0.28, length(distancia));
	float pulso = 0.90 + 0.10 * sin(TIME * 1.2);
	float sombra = (1.0 - smoothstep(0.07, 0.37, UV.y)) * 0.27;
	vec2 pixel = floor(UV * vec2(640.0, 360.0));
	float grano = fract(sin(dot(pixel, vec2(12.9898, 78.233))) * 43758.5453) - 0.5;
	vec3 fondo = sala.rgb * vec3(0.90, 1.0, 1.06) * (0.94 - sombra);
	vec3 luz = vec3(0.34, 0.77, 0.61) * halo * pulso * intensidad_terminal;
	COLOR = vec4(fondo + luz + grano * 0.012, sala.a);
}
