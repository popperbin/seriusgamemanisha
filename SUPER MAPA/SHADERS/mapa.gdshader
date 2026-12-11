
shader_type canvas_item;



uniform sampler2D mask_texture : filter_linear;
uniform sampler2D mask_luces : filter_linear;
uniform sampler2D mask_calor : filter_linear;

// ACTIVAR Y DESACTIVAR EFECTOS
uniform bool efecto_arena = false;
uniform bool efecto_luces = true;
uniform bool efecto_calor = false;

// ARENA
uniform float intensity : hint_range(0.0, 0.02) = 0.003;
uniform float speed : hint_range(0.0, 5.0) = 1.0;
uniform float frequency = 35.0;

// LUCES
uniform vec4 color_luz : source_color = vec4(1.0, 0.55, 0.12, 1.0);
uniform float intensidad_luz : hint_range(0.0, 3.0) = 1.2;
uniform float velocidad_luz : hint_range(0.1, 5.0) = 1.5;

// CALOR
uniform vec4 color_calor : source_color = vec4(1.0, 0.20, 0.02, 1.0);
uniform float intensidad_calor : hint_range(0.0, 2.0) = 0.6;

float hash21(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

void fragment() {

    vec4 original = texture(TEXTURE, UV);
    vec4 resultado = original;

    // 1. DISTORSION DE ARENA
    if (efecto_arena) {
      
		float mask = 1.0 - texture(mask_texture, UV).r;

        vec2 distortion = vec2(
            sin(UV.y * frequency + TIME * speed),
            cos(UV.x * frequency + TIME * speed)
        ) * intensity;

        vec4 efecto = texture(TEXTURE, UV + distortion);
        resultado = mix(resultado, efecto, mask);
    }

    // 2. LUCES DE VIGILANCIA
    if (efecto_luces) {
        float mascara = texture(mask_luces, UV).r;

        vec2 grid = UV * vec2(110.0, 62.0);
        vec2 celda = floor(grid);
        vec2 local = fract(grid);

        float azar = hash21(celda);

        vec2 centro = vec2(
            0.25 + hash21(celda + 3.1) * 0.5,
            0.25 + hash21(celda + 7.2) * 0.5
        );

        vec2 uv_luz = (celda + centro) / vec2(110.0, 62.0);
        float zona = texture(mask_luces, uv_luz).r;

        float distancia = distance(local, centro);
        float punto = 1.0 - smoothstep(0.015, 0.13, distancia);

        float parpadeo = 0.65 + 0.35 *
            sin(TIME * velocidad_luz * (1.0 + azar * 2.0) + azar * 30.0);

        float aparece = step(0.94, azar);

        float brillo = punto * zona * aparece * parpadeo * intensidad_luz;

        resultado.rgb += color_luz.rgb * brillo;
    }

    // 3. PUNTOS DE CALOR
    if (efecto_calor) {
        float mascara_calor = texture(mask_calor, UV).r;

        float variacion = 0.65 + 0.35 * sin(TIME * 2.0 + UV.x * 35.0 + UV.y * 25.0);

        resultado.rgb += color_calor.rgb * mascara_calor * variacion * intensidad_calor;
    }

    COLOR = resultado;
}
