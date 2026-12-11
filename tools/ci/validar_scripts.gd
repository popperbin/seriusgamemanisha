extends SceneTree

## INT-04 · Compila todos los GDScript del proyecto con los autoloads
## registrados (`--check-only` no los conoce y daba falsos negativos con
## `MusicaFondo` y `Expedicion`). Imprime `SCRIPTS OK n` si no hay errores.

var _fallos := 0
var _total := 0


func _process(_delta: float) -> bool:
	_recorrer("res://")
	print("autoloads: MusicaFondo=%s Expedicion=%s" % [root.has_node("MusicaFondo"), root.has_node("Expedicion")])
	if _fallos == 0:
		print("SCRIPTS OK %d" % _total)
	else:
		printerr("SCRIPTS FALLIDOS %d de %d" % [_fallos, _total])
	quit(1 if _fallos else 0)
	return true


func _recorrer(ruta: String) -> void:
	for carpeta in DirAccess.get_directories_at(ruta):
		if carpeta.begins_with(".") or carpeta in ["build", "docs"]:
			continue
		if FileAccess.file_exists(ruta.path_join(carpeta).path_join(".gdignore")):
			continue
		_recorrer(ruta.path_join(carpeta))
	for archivo in DirAccess.get_files_at(ruta):
		if archivo.get_extension() != "gd":
			continue
		_total += 1
		var script := ResourceLoader.load(ruta.path_join(archivo), "GDScript", ResourceLoader.CACHE_MODE_IGNORE) as GDScript
		if script == null or not script.can_instantiate():
			_fallos += 1
			printerr("FALLA ", ruta.path_join(archivo))
