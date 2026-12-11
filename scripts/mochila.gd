extends Node

signal objeto_guardado(id: StringName)
signal contenido_cambiado

var _objetos: Dictionary[StringName, Dictionary] = {}
var _recogidos: Dictionary[StringName, bool] = {}


func guardar_objeto(id: StringName, nombre: String, icono: Texture2D) -> void:
	if id.is_empty() or _recogidos.has(id):
		return

	_recogidos[id] = true
	_objetos[id] = {"nombre": nombre, "icono": icono}
	objeto_guardado.emit(id)
	contenido_cambiado.emit()


func tiene_objeto(id: StringName) -> bool:
	return _objetos.has(id)


func consumir_objeto(id: StringName) -> bool:
	var consumido := _objetos.erase(id)
	if consumido:
		contenido_cambiado.emit()
	return consumido


func obtener_objetos() -> Dictionary[StringName, Dictionary]:
	return _objetos.duplicate(true)
