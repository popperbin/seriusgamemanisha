shader_type canvas_item;
render_mode unshaded;

void fragment() {
	vec2 cuadricula = UV * vec2(36.0, 22.0);
	vec2 lineas = min(fract(cuadricula), 1.0 - fract(cuadricula));
	float linea = 1.0 - smoothstep(0.008, 0.026, min(lineas.x, lineas.y));
	float luz = 1.0 - smoothstep(0.0, 1.06, distance(UV, vec2(0.39, 0.19)));
	float grano = fract(sin(dot(floor(FRAGCOORD.xy), vec2(12.9898, 78.233))) * 43758.5453);
	vec3 base = mix(vec3(0.051, 0.070, 0.063), vec3(0.122, 0.149, 0.125), luz);
	COLOR = vec4(base + linea * 0.016 + (grano - 0.5) * 0.026, 1.0);
}
