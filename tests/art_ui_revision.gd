extends SceneTree

## INT-04 · Regresiones de arte e interfaz: iconografía ART-REV-02, maestros,
## NEAREST, escalas enteras y componentes UI-REV-02. Imprime `ARTE-UI OK`.

const ICONOS := ["agua", "barras", "botiquin", "caja", "folio_guardia", "inyeccion", "llave_estacion", "mochila", "mochila_abierta", "placa_lab", "racion", "radio", "receptor_manivela", "tarjeta_bunker_final", "terminal"]
const SUMINISTROS := ["botiquin", "agua", "barras", "racion", "inyeccion", "radio"]

var fallos := 0


func _initialize() -> void:
	revisar.call_deferred()


func comprobar(condicion: bool, texto: String) -> void:
	print(("  ok · " if condicion else "  FALLA · ") + texto)
	fallos += int(not condicion)


func revisar() -> void:
	print("· Catálogo ART-REV-02 (15 iconos)")
	for id in ICONOS:
		var nativo := load("res://assets/art_rev_02/inventario/32/%s.png" % id) as Texture2D
		var ui := load("res://assets/art_rev_02/inventario/64/%s.png" % id) as Texture2D
		comprobar(nativo != null and nativo.get_size() == Vector2(32, 32) and ui != null and ui.get_size() == Vector2(64, 64), id + " 32×32 y 64×64")
	var hud := FileAccess.get_file_as_string("res://scripts/mochila_hud.gd")
	for id in SUMINISTROS:
		comprobar(hud.contains('&"%s": preload("res://assets/art_rev_02/inventario/64/%s.png")' % [id, id]), "suministro %s usa su icono aprobado" % id)
	comprobar(not hud.contains("art_rev_01"), "sin iconos descartados de ART-REV-01 en la mochila")

	print("· Maestros aprobados")
	var maestro := load("res://assets/art_rev_02/maestros/confinado_maestro_56x66.png") as Texture2D
	var reposo := load("res://assets/art_rev_02/confinado/confinado_reposo.png") as Texture2D
	comprobar(maestro.get_size() == Vector2(56, 66), "El Confinado 56×66")
	comprobar(maestro.get_image().get_data() == reposo.get_image().get_data(), "el reposo del combate es el maestro aprobado")
	for vista in ["sur", "este", "norte"]:
		var lamina := load("res://assets/art_rev_02/maestros/cartografo_lucca_%s_24x40.png" % vista) as Texture2D
		comprobar(lamina.get_size() == Vector2(24, 40), "Cartógrafo A %s 24×40" % vista)

	print("· Muestreo y escalas")
	var cartografo := FileAccess.get_file_as_string("res://assets/art_char_01/cartografo/cartografo.tscn")
	comprobar(cartografo.contains("texture_filter = 1"), "Cartógrafo con NEAREST")
	var dados := FileAccess.get_file_as_string("res://scenes/levels/contencion/dados.tscn")
	var escalas := RegEx.create_from_string("escala_sprite = ([0-9.]+)")
	for resultado in escalas.search_all(dados):
		var valor := float(resultado.get_string(1))
		comprobar(is_equal_approx(valor, roundf(valor)), "actor de combate a escala entera (%s)" % resultado.get_string(1))
	comprobar(not dados.contains("respiracion_en_reposo = true"), "sin deformación subpíxel en reposo")
	var ficha := FileAccess.get_file_as_string("res://scenes/ui/ficha_mochila.tscn")
	comprobar(ficha.contains("custom_minimum_size = Vector2(64, 64)"), "fichas de mochila a 64×64 (2×)")

	print("· Componentes UI-REV-02")
	var Instrumentos := load("res://scripts/ui/instrumentos.gd")
	var tema: Theme = Instrumentos.tema()
	comprobar(tema.default_font_size == 22 and tema.has_stylebox("panel", "PanelContainer"), "tema instrumental")
	var barra := ProgressBar.new()
	for caso in [[80.0, "#a1bf82"], [20.0, "#fac770"], [8.0, "#ff937f"]]:
		barra.value = caso[0]
		Instrumentos.configurar_medidor(barra)
		var relleno := barra.get_theme_stylebox("fill") as StyleBoxFlat
		comprobar(relleno.bg_color.to_html(false) == caso[1].trim_prefix("#"), "medidor %d %% → %s" % [caso[0], caso[1]])
	barra.free()
	var supervivencia := FileAccess.get_file_as_string("res://scripts/supervivencia_hud.gd")
	comprobar(supervivencia.contains("UMBRAL_BAJO := 25.0") and supervivencia.contains("UMBRAL_CRITICO := 10.0"), "HUD de supervivencia con estados normal/bajo/crítico")

	print("ARTE-UI OK" if fallos == 0 else "ARTE-UI FALLÓ · %d" % fallos)
	quit(1 if fallos else 0)
