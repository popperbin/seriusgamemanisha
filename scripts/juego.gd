extends Node

const MenuPrincipal := preload("res://scripts/menu_principal.gd")

@export var escena_menu: PackedScene
@export_file("*.tscn") var ruta_jugabilidad: String

@onready var _menu: Node = $Menu
@onready var _jugabilidad: Node = $Jugabilidad

var _pantalla_activa: Node


func _ready() -> void:
	_mostrar_menu()


func _mostrar_menu() -> void:
	var menu := escena_menu.instantiate() as MenuPrincipal
	menu.ruta_partida = ruta_jugabilidad
	menu.partida_solicitada.connect(_iniciar_partida, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	_montar_pantalla(menu, _menu)


func _iniciar_partida(partida: Node) -> void:
	partida.menu_solicitado.connect(_mostrar_menu, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	_montar_pantalla(partida, _jugabilidad)


func _montar_pantalla(nueva: Node, contenedor: Node) -> void:
	if _pantalla_activa != null:
		_pantalla_activa.get_parent().remove_child(_pantalla_activa)
		_pantalla_activa.queue_free()
	_pantalla_activa = nueva
	contenedor.add_child(nueva)
