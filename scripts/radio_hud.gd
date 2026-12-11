extends CanvasLayer

const Bunquer := preload("res://scripts/bunquer.gd")
const SENAL_RECIBIDA := preload("res://scenes/ui/senal_recibida.tscn")
const SENAL_INICIAL := &"R00"

signal lectura_cambiada(leyendo: bool)

@onready var _boton: Button = %Radio
@onready var _marca: PanelContainer = %Marca
@onready var _contador: Label = %Contador
@onready var _aviso_emergencia: PanelContainer = %AvisoEmergencia

var _recibidas: Dictionary[StringName, bool] = {}
var _pendientes: Array[Dictionary] = []
var _aviso: CanvasLayer
var _destello: Tween
var _notificar := true


func _ready() -> void:
	_boton.pressed.connect(_abrir_senal)
	_actualizar_boton()


func recibir(bunquer: Bunquer) -> void:
	_registrar(StringName(bunquer.codigo), bunquer.titulo, bunquer.senal_emisor, bunquer.senal_mensaje, bunquer.senal_pista, bunquer.senal_voz)


func recibir_inicio(mensaje: String, pista: String, voz: AudioStream) -> void:
	_registrar(SENAL_INICIAL, "Emergencia", "Estación central SIA", mensaje, pista, voz)


func _registrar(id: StringName, sector: String, emisor: String, mensaje: String, pista: String, voz: AudioStream) -> void:
	if mensaje.is_empty() or _recibidas.has(id):
		return
	_recibidas[id] = true
	_pendientes.append({
		"id": id,
		"sector": sector,
		"emisor": emisor,
		"mensaje": mensaje,
		"pista": pista,
		"voz": voz,
	})
	_actualizar_boton()


func habilitar(disponible: bool, notificar := true) -> void:
	visible = disponible
	_notificar = notificar
	_actualizar_boton()


func apagar() -> void:
	_pendientes.clear()
	if esta_leyendo():
		_aviso.hide()
		_aviso.queue_free()
		_aviso = null
	habilitar(false, false)


func _enfocar() -> void:
	if visible and not _boton.disabled:
		_boton.grab_focus()


func esta_leyendo() -> bool:
	return is_instance_valid(_aviso)


func _abrir_senal() -> void:
	if not visible or _pendientes.is_empty() or esta_leyendo():
		return

	var transmision: Dictionary = _pendientes.pop_back()
	var aviso := SENAL_RECIBIDA.instantiate()
	aviso.sector = transmision["sector"]
	aviso.emisor = transmision["emisor"]
	aviso.mensaje = transmision["mensaje"]
	aviso.pista = transmision["pista"]
	aviso.voz = transmision["voz"]
	aviso.layer = maxi(aviso.layer, layer + 1)
	aviso.continuado.connect(_cerrar_senal, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	_aviso = aviso
	_actualizar_boton()
	lectura_cambiada.emit(true)
	add_child(aviso)


func _cerrar_senal() -> void:
	_aviso = null
	_actualizar_boton()
	_enfocar()
	lectura_cambiada.emit(false)


func _actualizar_boton() -> void:
	var cantidad := _pendientes.size()
	var texto := "Sin señales nuevas" if cantidad == 0 else "%d sin leer" % cantidad
	_boton.tooltip_text = texto
	_boton.accessibility_name = "Radio. " + texto
	_boton.disabled = not visible or cantidad == 0 or esta_leyendo()
	_marca.visible = visible and _notificar and cantidad > 0
	_contador.text = str(cantidad)
	var destellar := _notificar and not _boton.disabled
	_aviso_emergencia.visible = destellar and _pendientes.back()["id"] == SENAL_INICIAL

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
