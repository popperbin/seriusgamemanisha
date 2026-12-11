shader_type canvas_item;
render_mode unshaded;

uniform vec4 luz : source_color = vec4(0.66, 0.78, 0.46, 1.0);
uniform float impacto : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	vec2 centro = abs(UV - vec2(0.5));
	float perfil = max(centro.x, centro.y) + max(centro.x + centro.y - 0.89, 0.0);
	float marco = 1.0 - smoothstep(0.477, 0.488, perfil);
	float interior = 1.0 - smoothstep(0.455, 0.464, perfil);
	float brillo = 1.0 - smoothstep(0.07, 0.5, length(centro * vec2(1.1, 0.7)));
	float ranuras = step(0.390, centro.x) * (1.0 - step(0.447, centro.x));
	ranuras *= step(0.53, fract((UV.x + UV.y * 0.7) * 23.0));

	vec3 acero = vec3(0.065, 0.062, 0.050) + (1.0 - UV.y) * 0.025;
	acero += luz.rgb * (brillo * (0.055 + impacto * 0.16) + ranuras * 0.095);
	vec3 borde = luz.rgb * (0.22 + impacto * 0.32);
	COLOR = vec4(mix(borde, acero, interior), marco * 0.95);
}
