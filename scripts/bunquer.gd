extends Area2D

@export var titulo: String
@export var minijuego: PackedScene
@export var requiere_tarjeta := false

@onready var _etiqueta: Label = $Etiqueta


func _ready() -> void:
	mostrar_entrada(false)


func mostrar_entrada(cerca: bool, acceso_permitido := true) -> void:
	_etiqueta.text = titulo
	if cerca:
		_etiqueta.text += "\nEnter para entrar" if acceso_permitido else "\nRequiere la tarjeta\ndel Laboratorio"
