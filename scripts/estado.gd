extends Node

const ORDEN := ["almacen", "laboratorio", "contencion"]
const TARJETA := &"tarjeta_bunker_final"
const COSTE := {"agua": -10, "comida": -8, "energia": -10}
const PREMIOS := {
	"almacen": {"agua": 25, "comida": 20},
	"laboratorio": {"salud": 25},
	"contencion": {"energia": 25},
}

var barras: Dictionary
var completados: Array[String] = []
var bunker_actual := ""
var tarjeta := false
var llave := false

func _ready() -> void:
	reiniciar()

func reiniciar() -> void:
	barras = {"agua": 60, "comida": 60, "salud": 60, "energia": 60}
	completados.clear()
	bunker_actual = ""
	tarjeta = false
	llave = false

func siguiente() -> String:
	return ORDEN[completados.size()] if completados.size() < ORDEN.size() else ""

func entrar(id: String) -> bool:
	if id.is_empty() or id != siguiente() or bunker_actual != "" or derrota():
		return false
	if id == "contencion" and not tarjeta:
		return false
	bunker_actual = id
	_aplicar(COSTE)
	return true

func resolver(resultado: String, recompensa: StringName = &"", energia_gastada := 0) -> bool:
	if bunker_actual == "" or resultado not in ["victoria", "derrota", "abandono"]:
		return false
	if resultado == "victoria" and bunker_actual == "laboratorio" and recompensa != TARJETA:
		return false
	if bunker_actual == "contencion":
		_aplicar({"energia": -clampi(energia_gastada, 0, barras.energia)})
	if resultado == "victoria":
		_aplicar(PREMIOS[bunker_actual])
		completados.append(bunker_actual)
		tarjeta = tarjeta or recompensa == TARJETA
		llave = llave or bunker_actual == "contencion"
	elif resultado == "derrota":
		_aplicar({"salud": -15})
	bunker_actual = ""
	return true

func derrota() -> bool:
	return barras.salud == 0

func _aplicar(cambios: Dictionary) -> void:
	for barra in cambios:
		barras[barra] = clampi(barras[barra] + cambios[barra], 0, 100)
