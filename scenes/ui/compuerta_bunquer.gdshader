shader_type canvas_item;
render_mode unshaded;

uniform float cierre : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	float distancia = 1.0 - abs(UV.x * 2.0 - 1.0);
	float placa = step(distancia, cierre) * step(0.001, cierre);
	float canto = cierre - distancia;

	vec3 acero = mix(vec3(0.045, 0.065, 0.055), vec3(0.105, 0.15, 0.117), sin(UV.y * PI));
	acero *= 0.95 + 0.05 * cos(UV.y * 1380.0);
	float junta = 1.0 - smoothstep(0.003, 0.007, abs(fract(UV.y * 3.0) - 0.5));
	acero = mix(acero, vec3(0.022, 0.034, 0.027), junta * 0.85);

	float carril = step(0.008, canto) * (1.0 - step(0.047, canto));
	float veta = step(0.50, fract((UV.y + canto * 1.8) * 20.0));
	acero = mix(acero, mix(vec3(0.073, 0.095, 0.072), vec3(0.44, 0.32, 0.16), veta), carril);
	acero = mix(acero, vec3(0.37, 0.63, 0.48), (1.0 - smoothstep(0.002, 0.006, canto)) * 0.84);

	COLOR = vec4(acero, placa);
}
