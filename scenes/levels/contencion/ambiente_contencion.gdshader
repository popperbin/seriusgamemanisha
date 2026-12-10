shader_type canvas_item;
render_mode unshaded;

uniform float intensidad_alarma : hint_range(0.0, 0.5) = 0.20;

float foco(vec2 posicion, vec2 centro) {
	return 1.0 - smoothstep(0.025, 0.24, length((posicion - centro) * vec2(1.78, 1.0)));
}

void fragment() {
	vec4 sala = texture(TEXTURE, UV);
	float luces = foco(UV, vec2(0.44, 0.24)) + foco(UV, vec2(0.74, 0.46));
	float pulso = 0.73 + 0.27 * sin(TIME * 1.4);
	float sombra = (1.0 - smoothstep(0.08, 0.41, UV.y)) * 0.28;
	vec3 fondo = sala.rgb * (0.91 - sombra);
	vec3 alarma = vec3(0.83, 0.23, 0.13) * luces * pulso * intensidad_alarma;
	COLOR = vec4(fondo + alarma, sala.a);
}
