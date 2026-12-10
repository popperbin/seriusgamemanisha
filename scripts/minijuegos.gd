extends Node2D

signal terminado(resultado: String)

enum Minijuego { CARTAS, ROMPECABEZAS }

const Cartas := preload("res://scripts/parejas/tablero.gd")
const Rompecabezas := preload("res://scripts/rompecabezas/rompecabezas.gd")

## El mapa elige la escena activa antes de añadir Minijuegos al árbol.
@export var minijuego_inicial := Minijuego.CARTAS
@export_range(0, 99) var limite_intentos := 0
@export var capa_cartas: Cartas
@export var capa_rompecabezas: Rompecabezas


func _enter_tree() -> void:
	var jugar_cartas := minijuego_inicial == Minijuego.CARTAS
	capa_cartas.limite_intentos = limite_intentos
	_activar_capa(capa_cartas, jugar_cartas)
	_activar_capa(capa_rompecabezas, not jugar_cartas)


func _ready() -> void:
	capa_cartas.terminado.connect(terminado.emit)
	capa_rompecabezas.terminado.connect(terminado.emit)
	_configurar_prueba_local.call_deferred()


func obtener_recompensa() -> StringName:
	if minijuego_inicial == Minijuego.ROMPECABEZAS:
		return capa_rompecabezas.obtener_recompensa()
	return &""


func _activar_capa(capa: CanvasLayer, activa: bool) -> void:
	capa.visible = activa
	capa.process_mode = Node.PROCESS_MODE_INHERIT if activa else Node.PROCESS_MODE_DISABLED


func _configurar_prueba_local() -> void:
	var prueba_local := get_tree().current_scene == self
	capa_cartas.configurar_prueba_local(prueba_local)
	capa_rompecabezas.configurar_prueba_local(prueba_local)
