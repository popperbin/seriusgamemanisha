extends Node

signal objeto_guardado(id: StringName)

var _objetos: Dictionary[StringName, Dictionary] = {}


func guardar_objeto(id: StringName, nombre: String, icono: Texture2D) -> void:
	if id.is_empty() or _objetos.has(id):
		return

	_objetos[id] = {"nombre": nombre, "icono": icono}
	objeto_guardado.emit(id)


func obtener_objetos() -> Dictionary[StringName, Dictionary]:
	return _objetos.duplicate(true)
