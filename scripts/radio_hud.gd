extends CanvasLayer

## Radio de campo: indicador del HUD (Nicolain), registro consultable y
## Sintonía (INT-02). Las transmisiones salen de `data/narrativa/mensajes.json`
## y su estado (recibidas/leídas) vive en el autoload `Expedicion`.

const Bunquer := preload("res://scripts/bunquer.gd")
const Catalogo := preload("res://scripts/narrativa/catalogo.gd")
const Instrumentos := preload("res://scripts/ui/instrumentos.gd")
const SENAL_RECIBIDA := preload("res://scenes/ui/senal_recibida.tscn")
const SENAL_INICIAL := &"R00"

signal lectura_cambiada(leyendo: bool)
signal epilogo_terminado

@onready var _boton: Button = %Radio
@onready var _marca: PanelContainer = %Marca
@onready var _contador: Label = %Contador
@onready var _aviso_emergencia: PanelContainer = %AvisoEmergencia

## Pistas de objetivo de Nicolain asociadas a cada transmisión.
var _pistas: Dictionary[String, String] = {}
var _sectores: Dictionary[String, String] = {}
## Voces grabadas de Nicolain por transmisión (R00 y las de cada búnker).
var _voces: Dictionary[String, AudioStream] = {}
var _aviso: CanvasLayer
var _registro: CanvasLayer
var _destello: Tween
var _notificar := true


func _ready() -> void:
	_boton.pressed.connect(abrir_registro)
	_actualizar_boton()


func recibir(bunquer: Bunquer) -> void:
	var nuevas := false
	for id: String in Catalogo.POR_INSTALACION.get(bunquer.codigo, []):
		_sectores[id] = bunquer.titulo
		if not Catalogo.es_documento(id):
			_pistas[id] = bunquer.senal_pista
			if bunquer.senal_voz != null and not _voces.has(id):
				_voces[id] = bunquer.senal_voz
		nuevas = Expedicion.recibir(id) or nuevas
	if nuevas and _notificar and visible:
		MusicaFondo.aviso_radio()
	_actualizar_boton()


func recibir_inicio(_mensaje: String, pista: String, voz: AudioStream = null) -> void:
	_pistas[SENAL_INICIAL] = pista
	if voz != null:
		_voces[SENAL_INICIAL] = voz
	_sectores[SENAL_INICIAL] = "Emergencia"
	Expedicion.recibir(SENAL_INICIAL)
	_actualizar_boton()


func habilitar(disponible: bool, notificar := true) -> void:
	visible = disponible
	_notificar = notificar
	_actualizar_boton()


func apagar() -> void:
	cerrar_registro()
	if esta_leyendo():
		_aviso.hide()
		_aviso.queue_free()
		_aviso = null
	habilitar(false, false)


func esta_leyendo() -> bool:
	return is_instance_valid(_aviso) or is_instance_valid(_registro)


func _enfocar() -> void:
	if visible and not _boton.disabled:
		_boton.grab_focus()


# --- Registro consultable ---------------------------------------------------

func abrir_registro() -> void:
	if not visible or Expedicion.recibidas.is_empty():
		return
	if is_instance_valid(_aviso):
		return
	var nuevo := not is_instance_valid(_registro)
	cerrar_registro(false)
	_registro = CanvasLayer.new()
	_registro.name = "Registro"
	_registro.layer = layer + 1
	add_child(_registro)
	var sombra := ColorRect.new()
	sombra.color = Color(0.03, 0.05, 0.04, 0.72)
	sombra.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_registro.add_child(sombra)
	var centro := CenterContainer.new()
	centro.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_registro.add_child(centro)
	var panel := PanelContainer.new()
	panel.theme = Instrumentos.tema()
	panel.custom_minimum_size.x = 640
	centro.add_child(panel)
	var caja := VBoxContainer.new()
	caja.add_theme_constant_override(&"separation", 8)
	panel.add_child(caja)
	var titulo := Label.new()
	titulo.text = "Sintonía   /   Registro del medidor"
	titulo.add_theme_font_size_override(&"font_size", 30)
	titulo.add_theme_color_override(&"font_color", Color("#f0e6d0"))
	caja.add_child(titulo)
	var pendientes := Expedicion.sin_leer()
	caja.add_child(Instrumentos.lectura("%02d RECIBIDAS    %02d SIN LEER" % [Expedicion.recibidas.size(), pendientes.size()]))
	var primero: Button
	for id in Expedicion.recibidas:
		var mensaje := Catalogo.transmision(id)
		var quien: String = mensaje.lineas[0].quien
		var leido := id in Expedicion.leidas
		var fila := Button.new()
		fila.text = "%s   ·   %s   ·   %s   ·   %s" % [id, mensaje.titulo, Catalogo.emisor(quien).nombre_visible, "Leído" if leido else "Sin leer"]
		fila.alignment = HORIZONTAL_ALIGNMENT_LEFT
		fila.name = id
		if not leido:
			fila.add_theme_color_override(&"font_color", Color("#efc27a"))
		fila.pressed.connect(leer.bind(id))
		fila.focus_entered.connect(MusicaFondo.reproducir_ui.bind(&"foco"))
		caja.add_child(fila)
		if primero == null and not leido:
			primero = fila
	var cerrar := Button.new()
	cerrar.text = "Volver al mapa"
	cerrar.name = "Cerrar"
	cerrar.pressed.connect(cerrar_registro)
	caja.add_child(cerrar)
	(primero if primero != null else caja.get_child(2) as Button).grab_focus()
	MusicaFondo.cama_radio()
	MusicaFondo.reproducir_sintonia(&"barrido")
	if nuevo:
		lectura_cambiada.emit(true)
	_actualizar_boton()


func cerrar_registro(notificar := true) -> void:
	if not is_instance_valid(_registro):
		return
	_registro.hide()
	_registro.queue_free()
	_registro = null
	if notificar and not is_instance_valid(_aviso):
		MusicaFondo.reproducir_ambiente("exterior", 0.6)
		_actualizar_boton()
		_enfocar()
		lectura_cambiada.emit(false)


func leer(id: String) -> void:
	var mensaje := Catalogo.transmision(id)
	if mensaje.is_empty() or id not in Expedicion.recibidas:
		return
	cerrar_registro(false)
	Expedicion.marcar_leida(id)
	if Catalogo.es_documento(id):
		MusicaFondo.reproducir_ui(&"documento")
	_aviso = _sintonia(mensaje, _sectores.get(id, ""), _pistas.get(id, ""), _voces.get(id))
	_aviso.continuado.connect(_al_terminar_lectura, CONNECT_DEFERRED | CONNECT_ONE_SHOT)


func _al_terminar_lectura() -> void:
	_aviso = null
	abrir_registro()


func _sintonia(mensaje: Dictionary, sector: String, pista: String, voz: AudioStream = null) -> CanvasLayer:
	var aviso := SENAL_RECIBIDA.instantiate()
	aviso.voz = voz
	aviso.sector = (sector + "   ·   " if not sector.is_empty() else "") + str(mensaje.id)
	aviso.lineas = mensaje.lineas
	aviso.pista = pista
	aviso.layer = layer + 2
	aviso.linea_mostrada.connect(func(_i: int, quien: String): MusicaFondo.emisor(quien))
	add_child(aviso)
	return aviso


# --- Epílogo E01 ------------------------------------------------------------

## Secuencia de la Estación SIA: «Era una grabación…» → Refugio 07 responde.
func reproducir_epilogo() -> void:
	cerrar_registro(false)
	visible = true
	_boton.hide()
	_marca.hide()
	_aviso_emergencia.hide()
	Expedicion.recibir(Catalogo.EPILOGO)
	Expedicion.marcar_leida(Catalogo.EPILOGO)
	MusicaFondo.contexto("epilogo_silencio")
	_aviso = _sintonia(Catalogo.transmision(Catalogo.EPILOGO), "Estación SIA", "")
	_aviso.texto_final = "Ver resultado"
	_aviso.continuado.connect(func():
		_aviso = null
		epilogo_terminado.emit()
	, CONNECT_DEFERRED | CONNECT_ONE_SHOT)


func _unhandled_key_input(evento: InputEvent) -> void:
	if evento.is_action_pressed(&"ui_cancel") and is_instance_valid(_registro) and not is_instance_valid(_aviso):
		get_viewport().set_input_as_handled()
		cerrar_registro()


func _actualizar_boton() -> void:
	var cantidad := Expedicion.sin_leer().size()
	var texto := "Sin señales nuevas" if cantidad == 0 else "%d sin leer" % cantidad
	_boton.tooltip_text = texto
	_boton.accessibility_name = "Radio. " + texto
	_boton.disabled = not visible or Expedicion.recibidas.is_empty() or esta_leyendo()
	_marca.visible = visible and _notificar and cantidad > 0
	_contador.text = str(cantidad)
	var destellar := _notificar and visible and cantidad > 0 and not esta_leyendo()
	_aviso_emergencia.visible = destellar and Expedicion.sin_leer().back() == String(SENAL_INICIAL)

	if _destello != null:
		_destello.kill()
		_destello = null
	_boton.self_modulate.a = 1.0
	_marca.modulate.a = 1.0
	if destellar:
		_destello = create_tween().set_loops().set_trans(Tween.TRANS_SINE)
		_destello.tween_property(_boton, "self_modulate:a", 0.72, 0.52)
		_destello.parallel().tween_property(_marca, "modulate:a", 0.5, 0.52)
		_destello.tween_property(_boton, "self_modulate:a", 1.0, 0.52)
		_destello.parallel().tween_property(_marca, "modulate:a", 1.0, 0.52)
