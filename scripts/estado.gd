extends Node

## Estado persistente de la expedición (autoload `Expedicion`).
##
## INT-04 unifica la persistencia de INT-02 (cf9ffb7) con la supervivencia de
## Nicolain (037e0f1): un solo modelo por partida, creado de nuevo en cada
## `reiniciar()`. Jugabilidad, radio, mochila y pruebas leen este estado; no
## existe un segundo sistema de barras.

signal reiniciado
signal transmision_recibida(id: String)
signal transmision_leida(id: String)

const Supervivencia := preload("res://scripts/supervivencia.gd")
const ORDEN := ["almacen", "laboratorio", "contencion"]

var supervivencia: Supervivencia
var completados: Array[String] = []
var recibidas: Array[String] = []
var leidas: Array[String] = []
var derrotas_contencion := 0
var senal_transmitida := false
var partida := 0


func _ready() -> void:
	reiniciar()


func reiniciar() -> Supervivencia:
	supervivencia = Supervivencia.new()
	completados.clear()
	recibidas.clear()
	leidas.clear()
	derrotas_contencion = 0
	senal_transmitida = false
	partida += 1
	reiniciado.emit()
	return supervivencia


func siguiente() -> String:
	for id in ORDEN:
		if id not in completados:
			return id
	return ""


func completar(id: String) -> void:
	if id in ORDEN and id not in completados:
		completados.append(id)


func recibir(id: String) -> bool:
	if id.is_empty() or id in recibidas:
		return false
	recibidas.append(id)
	transmision_recibida.emit(id)
	return true


func marcar_leida(id: String) -> void:
	if id in recibidas and id not in leidas:
		leidas.append(id)
		transmision_leida.emit(id)


func sin_leer() -> Array[String]:
	var pendientes: Array[String] = []
	for id in recibidas:
		if id not in leidas:
			pendientes.append(id)
	return pendientes
