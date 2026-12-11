extends Node

const MenuPrincipal := preload("res://scripts/menu_principal.gd")

@export var escena_menu: PackedScene
@export var escena_prologo: PackedScene
@export_file("*.tscn") var ruta_jugabilidad: String

@onready var _menu: Node = $Menu
@onready var _jugabilidad: Node = $Jugabilidad
@onready var _cinematicas: Node = $Cinematicas

var _pantalla_activa: Node


func _ready() -> void:
	_mostrar_menu()


func _mostrar_menu() -> void:
	var menu := escena_menu.instantiate() as MenuPrincipal
	menu.ruta_partida = ruta_jugabilidad
	menu.partida_solicitada.connect(_preparar_partida, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	_montar_pantalla(menu, _menu)


func _preparar_partida(escena: PackedScene, probar_dados: bool) -> void:
	if probar_dados:
		_iniciar_partida(escena, true)
		return

	var prologo := escena_prologo.instantiate()
	prologo.terminado.connect(_iniciar_partida.bind(escena, false), CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	_montar_pantalla(prologo, _cinematicas)


func _iniciar_partida(escena: PackedScene, probar_dados: bool) -> void:
	var partida := escena.instantiate()
	partida.probar_dados = probar_dados
	partida.menu_solicitado.connect(_mostrar_menu, CONNECT_DEFERRED | CONNECT_ONE_SHOT)
	_montar_pantalla(partida, _jugabilidad)


func _montar_pantalla(nueva: Node, contenedor: Node) -> void:
	if _pantalla_activa != null:
		_pantalla_activa.get_parent().remove_child(_pantalla_activa)
		_pantalla_activa.queue_free()
	_pantalla_activa = nueva
	contenedor.add_child(nueva)
