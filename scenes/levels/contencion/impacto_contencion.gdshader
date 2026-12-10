shader_type canvas_item;
render_mode unshaded;

void fragment() {
	vec2 borde = min(UV, 1.0 - UV);
	float distancia = min(borde.x, borde.y);
	float interior = smoothstep(0.0, 0.052, distancia);
	float resplandor = 1.0 - smoothstep(0.045, 0.28, distancia);
	COLOR.a *= interior * (0.16 + resplandor * 0.46);
}
