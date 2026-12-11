extends Node

signal objeto_guardado(id: StringName)

var _objetos: Dictionary[StringName, Dictionary] = {}
var _recogidos: Dictionary[StringName, bool] = {}


func guardar_objeto(id: StringName, nombre: String, icono: Texture2D) -> void:
	if id.is_empty() or _recogidos.has(id):
		return

	_recogidos[id] = true
	_objetos[id] = {"nombre": nombre, "icono": icono}
	objeto_guardado.emit(id)


func tiene_objeto(id: StringName) -> bool:
	return _objetos.has(id)


func consumir_objeto(id: StringName) -> bool:
	return _objetos.erase(id)


func obtener_objetos() -> Dictionary[StringName, Dictionary]:
	return _objetos.duplicate(true)
