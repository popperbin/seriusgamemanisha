shader_type canvas_item;
render_mode unshaded;

uniform float avance : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	float diagonal = dot(UV, vec2(0.64, 0.36));
	float centro = mix(-0.16, 1.16, avance);
	float distancia = abs(diagonal - centro);
	float halo = 1.0 - smoothstep(0.015, 0.15, distancia);
	float reflejo = 1.0 - smoothstep(0.004, 0.04, distancia);
	vec2 borde = min(UV, 1.0 - UV);
	float mascara = smoothstep(0.0, 0.08, min(borde.x, borde.y));
	vec3 luz = mix(vec3(0.93, 0.68, 0.34), vec3(1.0, 0.89, 0.63), reflejo);
	COLOR = vec4(luz, (halo * 0.17 + reflejo * 0.15) * mascara);
}
