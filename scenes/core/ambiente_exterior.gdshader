shader_type canvas_item;
render_mode unshaded;

uniform sampler2D mascara_terreno : filter_linear, repeat_disable;
uniform sampler2D mascara_luces : filter_linear, repeat_disable;
uniform sampler2D mascara_calor : filter_linear, repeat_disable;

const vec2 CUADRICULA_LUCES = vec2(110.0, 62.0);
const vec3 COLOR_LUZ = vec3(1.0, 0.55, 0.12);
const vec3 COLOR_CALOR = vec3(1.0, 0.20, 0.02);

varying vec4 modulacion;

void vertex() {
	modulacion = COLOR;
}

float azar_celda(vec2 celda) {
	vec2 punto = fract(celda * vec2(123.34, 456.21));
	punto += dot(punto, punto + 45.32);
	return fract(punto.x * punto.y);
}

void fragment() {
	float terreno = 1.0 - texture(mascara_terreno, UV).r;
	vec2 onda = vec2(sin(UV.y * 35.0 + TIME), cos(UV.x * 35.0 + TIME));
	vec2 uv_terreno = clamp(UV + onda * 0.001 * terreno, vec2(0.0), vec2(1.0));
	vec4 paisaje = texture(TEXTURE, uv_terreno);

	vec2 celda = floor(UV * CUADRICULA_LUCES);
	float azar = azar_celda(celda);
	vec2 centro = vec2(0.25) + 0.5 * vec2(azar_celda(celda + 3.1), azar_celda(celda + 7.2));
	vec2 uv_luz = (celda + centro) / CUADRICULA_LUCES;
	float luces = texture(mascara_luces, uv_luz).r;
	float radio = distance(fract(UV * CUADRICULA_LUCES), centro);
	float punto = 1.0 - smoothstep(0.015, 0.13, radio);
	float pulso_luz = 0.65 + 0.35 * sin(TIME * 5.0 * (1.0 + azar * 2.0) + azar * 30.0);
	paisaje.rgb += COLOR_LUZ * punto * luces * step(0.94, azar) * pulso_luz * 2.0;

	float calor = texture(mascara_calor, UV).r;
	float pulso_calor = 0.65 + 0.35 * sin(TIME * 2.0 + dot(UV, vec2(35.0, 25.0)));
	paisaje.rgb += COLOR_CALOR * calor * pulso_calor * 0.22;
	COLOR = paisaje * modulacion;
}
